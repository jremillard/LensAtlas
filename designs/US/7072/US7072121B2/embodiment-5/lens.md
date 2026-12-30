# Zoom lens, 3 elements, 2.13 to 4.2619 mm, f/2.89 to 4.28

- lens: US7072121B2/embodiment-5
- source: US7072121B2
- example: Embodiment 5, tables 9 and 10 in text.md
- type: zoom lens
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 2.13 to 4.2619
- f_number: 2.89 to 4.28
- half_field_deg: 33.19 to 17.18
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
| 1 | 2.13 | 2.89 | 33.19 | 2.924 | 0.617 | 0.347 | 0.884658 |
| 2 | 3.2 | 3.61 | 22.765 | 1.922 | 0.677 | 1.044 | 0.884658 |
| 3 | 4.2619 | 4.28 | 17.18 | 1.4 | 0.749 | 1.684 | 0.884658 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 7.809 | 0.47 | 1.5247 / 56.2 | element 1, asphere |
| 2 | 1.204 | d2 | air | asphere |
| 3 | 1.354 | 1 | 1.5247 / 56.2 | stop, asphere |
| 4 | -2.63 | d4 | air | asphere |
| 5 | 9.92 | 0.4 | 1.607 / 27 | element 3, asphere |
| 6 | 1.666 | d6 | air | asphere |
| 7 | infinity | 0.55 | 1.517 / 64.2 | cover glass |
| 8 | infinity | 0.4 | air |  |
| 9 | infinity | 0.4 | 1.517 / 64.2 | cover glass |
| 10 | infinity | d10 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | -2.80418E-02 | 2.24581E-02 | -5.83664E-03 | 7.06179E-04 |
| 2 | 0 | -5.7311E-02 | 3.37406E-02 | -2.84091E-02 | 1.43394E-02 |
| 3 | -0.334581 | -4.31923E-02 | -1.45271E-02 | -5.48452E-03 | -4.88089E-02 |
| 4 | 2.070253 | -4.35529E-02 | 4.78084E-02 | -9.03417E-02 | 2.80999E-02 |
| 5 | 0 | -4.87796E-01 | 4.49262E-01 | -9.79384E-01 | 1.06765E+00 |
| 6 | 0 | -3.80638E-01 | 6.00693E-01 | -7.45534E-01 | 6.83815E-01 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 2.13 | mm | 0.00852 | printed | Embodiment 5, tables 9 and 10 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 0.884658 | mm | 0.03 | printed | Embodiment 5, tables 9 and 10 in text.md |
| f_2 | focal length | position 2 | 3.2 | mm | 0.0128 | printed | Embodiment 5, tables 9 and 10 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 0.884658 | mm | 0.03 | printed | Embodiment 5, tables 9 and 10 in text.md |
| f_3 | focal length | position 3 | 4.2619 | mm | 0.017 | printed | Embodiment 5, tables 9 and 10 in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 0.884658 | mm | 0.03 | printed | Embodiment 5, tables 9 and 10 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The stop lies on a lens face.
- The table was read by an AI from the text of the patent and traced before it was taken.
