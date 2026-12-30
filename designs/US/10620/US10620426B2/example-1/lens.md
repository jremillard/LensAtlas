# Camera lens with a curved image and a diffractive surface, 2 elements, 3.268 mm, f/1.8

- lens: US10620426B2/example-1
- source: US10620426B2
- example: Example 1, in text.md
- type: camera lens
- elements: 2
- surfaces: sphere, even asphere, diffractive
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.268
- f_number: 1.8
- half_field_deg: 35
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens with a curved image and a diffractive surface from the patent "Image pickup apparatus
and capsule endoscope" by OLYMPUS CORPORATION. It has 2 lens elements. The image lies on a sphere
that is concave to the object, and a diffractive surface corrects the color.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- Diffractive surface: it adds the optical path φ(r) = C2 r² + C4 r⁴ + C6 r⁶ + C8 r⁸ in mm at the
  design wavelength of 0.54607 um, first order. At another wavelength λ the path is φ λ / 0.54607 (λ
  in um). A negative C2 focuses.

## System

- Object at infinity.
- Stop: surface 2.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 35 degrees.
- Image: surface 5, sphere with the radius -4.92333.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.62689 | 1.502606 | 1.806098/40.8817 | asphere |
| 2 | infinity | 0 | air | stop |
| 3 | infinity | 2.877141 | 1.806098/40.8817 |  |
| 4 | -5.90788 | 1.501005 | air | asphere, diffractive |
| 5 | -4.92333 |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 1 | -1 | -4.47738E-04 | -7.16882E-05 |
| 4 | -1 | -5.33779E-03 | 5.85234E-03 |

| surface | C2 | C4 | C6 | C8 |
|---|---|---|---|---|
| 4 | -0.02114 | 0.013198 | -0.0059616 | 0.00059691 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.268 | mm | 0.0131 | printed | data of Example 1 in text.md |
| ih | image height of the chief ray, magnitude | 35 deg | 2 | mm | 0.04 | printed | data of Example 1 in text.md |

## Printed but not compared

- The aberration curves are in the drawings, which were not looked at.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
