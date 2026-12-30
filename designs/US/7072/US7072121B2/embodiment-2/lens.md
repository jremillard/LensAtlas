# Zoom lens, 3 elements, 1.95 to 3.86 mm, f/2.9 to 4.07

- lens: US7072121B2/embodiment-2
- source: US7072121B2
- example: Embodiment 2, tables 3 and 4 in text.md
- type: zoom lens
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1.95 to 3.86
- f_number: 2.9 to 4.07
- half_field_deg: 35.43 to 18.84
- wavelength_um: 0.5876
- reading: AI

## Description

A small zoom lens by Samsung Techwin for phones, from the patent "Zoom lens". It has only three
lenses, all of plastic with aspheric faces, and each of them moves by itself.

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
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d2 | d4 | d6 | d10 |
|---|---|---|---|---|---|---|---|
| 1 | 1.95 | 2.9 | 35.43 | 2.86 | 0.54 | 1.187 | 0.645866 |
| 2 | 2.99 | 3.56 | 23.925 | 1.832 | 0.639 | 1.854 | 0.645866 |
| 3 | 3.86 | 4.07 | 18.84 | 1.33 | 0.784 | 2.269 | 0.645866 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 44.986 | 0.45 | 1.5247 / 56.2 | element 1, asphere |
| 2 | 1.275 | d2 | air |  |
| 3 | 1.51 | 1 | 1.5247 / 56.2 | stop, asphere |
| 4 | -2.064 | d4 | air | asphere |
| 5 | -9.488 | 0.45 | 1.607 / 27 | element 3, asphere |
| 6 | 3.287 | d6 | air | asphere |
| 7 | infinity | 0.3 | 1.517 / 64.2 | cover glass |
| 8 | infinity | 0.2 | air |  |
| 9 | infinity | 0.4 | 1.517 / 64.2 | cover glass |
| 10 | infinity | d10 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 1.4383E-02 | -5.60565E-03 | 3.34813E-03 | -6.81595E-04 |
| 3 | 0 | -5.3426E-02 | -2.23452E-02 | -3.43808E-02 | -1.61967E-02 |
| 4 | 0 | 2.18562E-03 | -4.07056E-02 | 1.6592E-02 | -2.57194E-02 |
| 5 | 0 | -6.82872E-02 | 7.83944E-02 | -2.31453E-01 | 2.2658E-01 |
| 6 | 0 | 5.95043E-02 | 1.410757E-02 | 2.43152E-01 | -2.0321E-01 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf_1 | paraxial focus from the last surface | position 1 | 0.645866 | mm | 0.03 | printed | Embodiment 2, tables 3 and 4 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 0.645866 | mm | 0.03 | printed | Embodiment 2, tables 3 and 4 in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 0.645866 | mm | 0.03 | printed | Embodiment 2, tables 3 and 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The stop lies on a lens face.
- The middle focal length is printed 2.30 mm. The table gives 2.99 mm, and this fits the printed
  field of 47.85 degrees. At the short end the table gives 1.985 mm for the printed 1.95. The image
  stays in place at all three positions, so the table is right.
- The table was read by an AI from the text of the patent and traced before it was taken.
