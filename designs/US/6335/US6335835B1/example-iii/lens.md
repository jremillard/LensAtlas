# Single-use camera lens, 2 elements, 23.58 mm, f/8

- lens: US6335835B1/example-iii
- source: US6335835B1
- example: Example III, table III, in text.md
- type: single-use camera lens
- elements: 2
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 23.58
- f_number: 8
- half_field_deg: 34.57
- wavelength_um: 0.5876
- reading: AI

## Description

A single-use camera lens by Fuji Photo Film Co., Ltd. from the patent "Taking lens for fixed-focus
photographic camera". It has 2 elements and 2 aspheric surfaces. The focal length is 23.58 mm at
f/8, with a half field of 34.57 degrees.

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
- Half field: 34.57 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 4.421 | 2.21 | 1.492 / 57.5 | element 1 |
| 2 | 3.895 | 0.54 | air | asphere |
| 3 | infinity | 0.54 | air | stop |
| 4 | -16.651 | 0.9 | 1.492 / 57.5 | element 2 |
| 5 | -6.766 | 19.81 | air | to the image, asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | 0 | 1.4744E-03 | 1.9603E-03 | -9.113E-04 | 2.3085E-04 |
| 5 | 0 | -9.6301E-04 | -1.0311E-03 | 2.9353E-04 | -4.1019E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 23.58 | mm | 0.0943 | printed | Example III, table III, in text.md |
| bf | paraxial focus from the last surface |  | 19.81 | mm | 0.03 | printed | Example III, table III, in text.md |
| f_element1 | focal length of the first element | surfaces 1 and 2 | 172.16 | mm | 0.689 | printed | below table III in text.md |
| f_element2 | focal length of the second element | surfaces 4 and 5 | 22.49 | mm | 0.09 | printed | below table III in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The film is bent: the last line of the table (Lp) gives it a radius of -145.7 mm. It is bent in
  one direction only, so the image surface is a cylinder. The text does not say more than "in a
  direction of film movement". The file gives a flat image.
- Printed half diameters of the surfaces in mm: 2.6, 1.44, 1.23, 1.46, 1.78.
- The table was read by an AI from the text of the patent and traced before it was taken.
