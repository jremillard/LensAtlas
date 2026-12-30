# Zoom lens, 4 elements, 3.2 to 6 mm, f/2.8 to 3.9

- lens: US7019912B2/embodiment-1
- source: US7019912B2
- example: Embodiment 1, table 1 in text.md
- type: zoom lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 3.2 to 6
- f_number: 2.8 to 3.9
- half_field_deg: 36.9 to 17.9
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by PENTAX Corporation from the patent "Zoom lens system". It has 4 elements and 5
aspheric surfaces. The focal length is 3.2 to 6 mm at f/2.8 to 3.9, with a half field of 36.9 to
17.9 degrees. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: behind surface 2, at the distance s2 in the table, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d2 | s2 | d6 | d8 | d10 |
|---|---|---|---|---|---|---|---|---|
| 1 | 3.2 | 2.8 | 36.9 | 4.3 | 4.1 | 0.49 | 1.26 | 0.51 |
| 2 | 6 | 3.9 | 17.9 | 1.65 | 1.45 | 3.14 | 1.26 | 0.51 |

d2 is the whole space behind surface 2. s2 is the part of it in front of the stop.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.8 | 1.48749 / 70.2 | element 1 |
| 2 | 3.146 | d2 | air |  |
| 3 | 1.943 | 1.77 | 1.48749 / 70.2 | element 2, asphere |
| 4 | -1.937 | 0.34 | air | asphere |
| 5 | -2.095 | 0.7 | 1.58547 / 29.9 | element 3 |
| 6 | 8.622 | d6 | air | asphere |
| 7 | 5.712 | 1.35 | 1.49176 / 57.4 | element 4, asphere |
| 8 | -15.482 | d8 | air | asphere |
| 9 | infinity | 0.5 | 1.51633 / 64.1 | plate |
| 10 | infinity | d10 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 3 | 0 | -1.2184E-02 | 4.5292E-04 | -8.0898E-03 |
| 4 | 0 | 4.0594E-02 | -1.7022E-02 | 0 |
| 6 | -1 | -1.2596E-02 | 1.5171E-02 | 5.0995E-03 |
| 7 | 0 | 1.3489E-02 | -4.4215E-04 | 0 |
| 8 | 0 | 5.2724E-02 | -6.0178E-03 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 3.2 | mm | 0.0128 | printed | Embodiment 1, table 1 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 0.51 | mm | 0.03 | printed | Embodiment 1, table 1 in text.md |
| f_2 | focal length | position 2 | 6 | mm | 0.024 | printed | Embodiment 1, table 1 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 0.51 | mm | 0.03 | printed | Embodiment 1, table 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The image distance is printed as fB. The table gives values a few hundredths of a millimeter
  different.
- The table was read by an AI from the text of the patent and traced before it was taken.
