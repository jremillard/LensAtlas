# Zoom lens, 12 elements, 4.8 to 12.8 mm, f/2.58 to 4.8

- lens: US6900947B2/example-6
- source: US6900947B2
- example: Example 6 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere, conic
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.8 to 12.8
- f_number: 2.58 to 4.8
- half_field_deg: 32
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Minolta Co., Ltd. from the patent "Imaging lens device". It has 12 elements and 5
aspheric surfaces. The focal length is 4.8 to 12.8 mm at f/2.58 to 4.8, with a half field of 32
degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 8.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d7 | d14 | d18 | d22 |
|---|---|---|---|---|---|---|---|
| 1 | 4.8 | 2.58 | 32 | 15.275 | 1.17 | 6.86 | 1.072785 |
| 2 | 7.8 | 3.57 | not given | 8.982 | 10.323 | 4 | 1.069799 |
| 3 | 12.8 | 4.8 | not given | 2.8 | 18.245 | 2.259 | 1.074961 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 22.792 | 1 | 1.80432 / 40.9 | element 1, asphere |
| 2 | 6.229 | 2.5 | air | asphere |
| 3 | infinity | 7.2 | 1.84666 / 23.82 | element 2 |
| 4 | infinity | 0.831 | air |  |
| 5 | -24.708 | 0.5 | 1.5168 / 64.2 | element 3 |
| 6 | 8.329 | 2.145 | 1.62004 / 36.29 | element 4 |
| 7 | -32.788 | d7 | air |  |
| 8 | infinity | 0 | air | stop |
| 9 | 6.608 | 2.471 | 1.68893 / 31.16 | element 5, asphere |
| 10 | 5.889 | 1.489 | 1.7725 / 49.62 | element 6 |
| 11 | -56.295 | 0.5 | 1.74077 / 27.76 | element 7 |
| 12 | 5.472 | 0.711 | air |  |
| 13 | 16.423 | 1.138 | 1.7433 / 49.22 | element 8 |
| 14 | -28.916 | d14 | air |  |
| 15 | -8.438 | 0.8 | 1.6727 / 32.17 | element 9 |
| 16 | -27.478 | 0.1 | air |  |
| 17 | 14.047 | 1.91 | 1.522 / 52.2 | element 10, asphere |
| 18 | -8.669 | d18 | air | asphere |
| 19 | infinity | 1.4 | 1.64426 / 69.6 | filter or cover glass, element 11 |
| 20 | infinity | 0.5 | air |  |
| 21 | infinity | 0.5 | 1.6168 / 64.2 | filter or cover glass, element 12 |
| 22 | infinity | d22 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | 4.492 | 0 | 0 | 0 | 0 | 0 |
| 2 | 0.0396 | -1.595E-04 | -4.8677E-06 | 1.1077E-07 | -7.1574E-09 | 0 |
| 9 | 0.0745 | -2.1338E-04 | -2.7376E-06 | -1.2249E-07 | 0 | 0 |
| 17 | -13.88 | 6.2509E-04 | -4.6408E-05 | 3.9484E-06 | -1.7953E-07 | 0 |
| 18 | -1.99348 | -1.3615E-06 | -2.0891E-05 | 1.5372E-06 | 4.9048E-09 | -5.3253E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.8 | mm | 0.0192 | printed | Example 6 in text.md |
| f_2 | focal length | position 2 | 7.8 | mm | 0.0312 | printed | Example 6 in text.md |
| f_3 | focal length | position 3 | 12.8 | mm | 0.0512 | printed | Example 6 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The half field is printed for the short end only, in the table of the condition values.
- Check with real rays: at the printed F-numbers all light from the middle of the picture meets
  within 0.0014 mm of the axis, after refocusing.
- The table was read by an AI from the text of the patent and traced before it was taken.
