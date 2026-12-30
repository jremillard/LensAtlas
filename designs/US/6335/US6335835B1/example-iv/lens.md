# Single-use camera lens, 2 elements, 23.58 mm, f/8

- lens: US6335835B1/example-iv
- source: US6335835B1
- example: Example IV, table IV, in text.md
- type: single-use camera lens
- elements: 2
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 23.58
- f_number: 8
- half_field_deg: 34.3
- wavelength_um: 0.5876
- reading: AI

## Description

A single-use camera lens by Fuji Photo Film Co., Ltd. from the patent "Taking lens for fixed-focus
photographic camera". It has 2 elements and 2 aspheric surfaces. The focal length is 23.58 mm at
f/8, with a half field of 34.3 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 34.3 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 4.693 | 2.63 | 1.492 / 57.5 | element 1 |
| 2 | 4.246 | 0.46 | air | asphere |
| 3 | infinity | 0.65 | air | stop |
| 4 | -21.274 | 0.93 | 1.492 / 57.5 | element 2 |
| 5 | -7.86 | 19.08 | air | to the image, asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | 0 | 1.1653E-03 | 1.5183E-03 | -5.8753E-04 | 1.2002E-04 |
| 5 | 0.5518 | -1.3058E-03 | -1.0506E-04 | -3.6916E-05 | 3.644E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 23.58 | mm | 0.0943 | printed | Example IV, table IV, in text.md |
| bf | paraxial focus from the last surface |  | 19.08 | mm | 0.03 | printed | Example IV, table IV, in text.md |
| f_element1 | focal length of the first element | surfaces 1 and 2 | 96.56 | mm | 0.386 | printed | below table IV in text.md |
| f_element2 | focal length of the second element | surfaces 4 and 5 | 24.77 | mm | 0.0991 | printed | below table IV in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The film is bent: the last line of the table (Lp) gives it a radius of -145.7 mm. It is bent in
  one direction only, so the image surface is a cylinder. The text does not say more than "in a
  direction of film movement". The file gives a flat image.
- Printed half diameters of the surfaces in mm: 2.67, 1.3, 1.2, 1.56, 1.98.
- The table was read by an AI from the text of the patent and traced before it was taken.
