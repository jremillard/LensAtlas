# Camera lens with a curved image and a diffractive surface, 4 elements, 3.3873 mm, f/1.8041

- lens: US10620426B2/example-4
- source: US10620426B2
- example: Example 4, in text.md
- type: camera lens
- elements: 4
- surfaces: sphere, even asphere, diffractive
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.3873
- f_number: 1.8041
- half_field_deg: 35
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens with a curved image and a diffractive surface from the patent "Image pickup apparatus
and capsule endoscope" by OLYMPUS CORPORATION. It has 4 lens elements. The image lies on a sphere
that is concave to the object, and a diffractive surface corrects the color.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- Diffractive surface: it adds the optical path φ(r) = C2 r² + C4 r⁴ + C6 r⁶ in mm at the design
  wavelength of 0.54607 um, first order. At another wavelength λ the path is φ λ / 0.54607 (λ in
  um). A negative C2 focuses.

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 35 degrees.
- Image: surface 8, sphere with the radius -4.72633.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 5 | 0.3 | 1.640220/23.3800 |  |
| 2 | 5 | 0.3 | 1.699860/36.4400 | diffractive |
| 3 | 5 | 0.3 | air |  |
| 4 | 4.35362 | 2.213781 | 1.806098/40.8817 | asphere |
| 5 | infinity | 0 | air | stop |
| 6 | infinity | 1.672909 | 1.806098/40.8817 |  |
| 7 | -4.17 | 1.81442 | air | asphere |
| 8 | -4.72633 |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 4 | -1 | 7.87316E-04 | -1.94409E-03 |
| 7 | -1 | 3.25146E-03 | 6.18141E-04 |

| surface | C2 | C4 | C6 |
|---|---|---|---|
| 2 | -0.0042001 | 0.0021479 | -0.00046607 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.3873 | mm | 0.0135 | printed | data of Example 4 in text.md |
| ih | image height of the chief ray, magnitude | 35 deg | 2 | mm | 0.04 | printed | data of Example 4 in text.md |

## Printed but not compared

- The aberration curves are in the drawings, which were not looked at.

## Notes

- Diffractive surface: the patent uses the order -1, so its coefficients have the other sign here.
- The table was read by an AI from the text of the patent and traced before it was taken.
