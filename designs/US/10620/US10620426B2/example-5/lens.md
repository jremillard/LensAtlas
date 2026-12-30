# Objective for a capsule endoscope with a diffractive surface, 4 elements, 0.999 mm, f/3.4734

- lens: US10620426B2/example-5
- source: US10620426B2
- example: Example 5, in text.md
- type: endoscope objective
- elements: 4
- surfaces: sphere, even asphere, diffractive
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 0.999
- f_number: 3.4734
- half_field_deg: 81
- wavelength_um: 0.5876
- reading: AI

## Description

An objective for a capsule endoscope with a diffractive surface from the patent "Image pickup
apparatus and capsule endoscope" by OLYMPUS CORPORATION. It has 4 lens elements. The image lies on a
sphere that is concave to the object, and a diffractive surface corrects the color.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- Diffractive surface: it adds the optical path φ(r) = C4 r⁴ + C6 r⁶ in mm at the design wavelength
  of 0.54607 um, first order. At another wavelength λ the path is φ λ / 0.54607 (λ in um). A
  negative C2 focuses.

## System

- Object at a distance of 10 from surface 1.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 81 degrees.
- Image: surface 9, sphere with the radius -2.16926.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -3.93249 | 0.307754 | 1.531100/56.0000 | asphere |
| 2 | 7.67122 | 0.034922 | air | asphere |
| 3 | infinity | 0 | air | stop |
| 4 | infinity | 0.336921 | 1.531100/56.0000 |  |
| 5 | -0.45458 | 0.1 | air |  |
| 6 | -2 | 0.2 | 1.699860/36.4400 |  |
| 7 | -2 | 0.2 | 1.640220/23.3800 | diffractive |
| 8 | -2 | 0.902739 | air |  |
| 9 | -2.16926 |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | 0 | -3.83048E-01 | 3.71317E+00 | -8.35477E+00 |
| 2 | 0 | 3.37881E+00 | 0 | 0 |

| surface | C4 | C6 |
|---|---|---|
| 7 | -0.18037 | 0.081013 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 0.999 | mm | 0.004 | printed | data of Example 5 in text.md |
| ih | image height of the chief ray, magnitude | 81 deg | 0.98 | mm | 0.0196 | printed | data of Example 5 in text.md |

## Printed but not compared

- The aberration curves are in the drawings, which were not looked at.

## Notes

- Focal length: the table gives 1.003 mm, the patent prints 0.999.
- The table was read by an AI from the text of the patent and traced before it was taken.
