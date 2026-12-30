# Zoom lens with a slightly curved image and a diffractive surface, 6 elements, 5 mm, f/3.56

- lens: US10620426B2/example-6
- source: US10620426B2
- example: Example 6, in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere, diffractive
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.0
- f_number: 3.56
- half_field_deg: 41.3369
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens with a slightly curved image and a diffractive surface from the patent "Image pickup
apparatus and capsule endoscope" by OLYMPUS CORPORATION. It has 6 lens elements. Two groups move. A
diffractive surface behind the second group corrects the color.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- Diffractive surface: it adds the optical path φ(r) = C4 r⁴ + C6 r⁶ + C8 r⁸ in mm at the design
  wavelength of 0.58756 um, first order. At another wavelength λ the path is φ λ / 0.58756 (λ in
  um). A negative C2 focuses.

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image: surface 14, sphere with the radius -70.

| position | d4 | d11 | F-number | half field (deg) |
|---|---|---|---|---|
| 1 | 14.235689 | 6.448805 | 3.56 | 41.3369 |
| 2 | 4.618433 | 10.510303 | 4.68 | 21.35 |
| 3 | 1.499323 | 14.409341 | 5.76 | 14.546 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 50.68527 | 1.1 | 1.806098/40.8817 |  |
| 2 | 4.27249 | 1.584921 | air | asphere |
| 3 | 7.04632 | 2.588126 | 2.0006/25.458 |  |
| 4 | 12.51407 | d4 | air |  |
| 5 | infinity | -0.3 | air | stop |
| 6 | 4.2859 | 4.15 | 1.496999/81.5459 | asphere |
| 7 | -6.4499 | 1.468289 | 1.688931/31.0778 |  |
| 8 | -21.29464 | 1 | air | asphere |
| 9 | -20 | 0.5 | 1.699860/36.4400 |  |
| 10 | -20 | 0.5 | 1.640220/23.3800 | diffractive |
| 11 | -20 | d11 | air |  |
| 12 | infinity | 0.5 | 1.516330/64.1420 | plane-parallel plate |
| 13 | infinity | 1 | air |  |
| 14 | -70 |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -1.37798 | 1.44019E-03 | 2.81264E-06 | 2.91555E-07 | -8.46747E-09 |
| 6 | -1.858736 | 2.53354E-03 | 3.23612E-05 | 1.13237E-07 | 0 |
| 8 | 0 | 2.11282E-03 | 9.7595E-05 | 3.54338E-05 | -3.56804E-06 |

| surface | C4 | C6 | C8 |
|---|---|---|---|
| 10 | -2.3859e-05 | -3.5769e-05 | 1.0701e-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5 | mm | 0.02 | printed | data of Example 6 in text.md |
| ih_1 | image height of the chief ray, magnitude | 41.3369 deg, position 1 | 3.8 | mm | 0.076 | printed | data of Example 6 in text.md |
| f_2 | focal length | position 2 | 10 | mm | 0.04 | printed | data of Example 6 in text.md |
| ih_2 | image height of the chief ray, magnitude | 21.35 deg, position 2 | 3.8 | mm | 0.076 | printed | data of Example 6 in text.md |
| f_3 | focal length | position 3 | 14.8 | mm | 0.0592 | printed | data of Example 6 in text.md |
| ih_3 | image height of the chief ray, magnitude | 14.546 deg, position 3 | 3.8 | mm | 0.076 | printed | data of Example 6 in text.md |

## Printed but not compared

- The aberration curves are in the drawings, which were not looked at.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
