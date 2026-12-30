# Zoom lens, 3 elements, 1.81 to 4.46 mm, f/2.84 to 4.3

- lens: US7072121B2/embodiment-3
- source: US7072121B2
- example: Embodiment 3, tables 5 and 6 in text.md
- type: zoom lens
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1.81 to 4.46
- f_number: 2.84 to 4.3
- half_field_deg: 36.905 to 16.27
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
| 1 | 1.81 | 2.84 | 36.905 | 4.331 | 0.6 | 0.356 | 0.866383 |
| 2 | 2.53 | 3.31 | 27.875 | 3.043 | 0.623 | 0.857 | 0.866383 |
| 3 | 4.46 | 4.3 | 16.27 | 1.402 | 0.836 | 1.663 | 0.866383 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 9.084 | 0.45 | 1.5247 / 56.2 | element 1, asphere |
| 2 | 1.38 | d2 | air | asphere |
| 3 | 1.487 | 0.98 | 1.5247 / 56.2 | stop, asphere |
| 4 | -2.007 | d4 | air | asphere |
| 5 | -1.982 | 0.4 | 1.607 / 27 | element 3, asphere |
| 6 | 12.175 | d6 | air | asphere |
| 7 | infinity | 0.55 | 1.517 / 64.2 | cover glass |
| 8 | infinity | 0.4 | air |  |
| 9 | infinity | 0.4 | 1.517 / 64.2 | cover glass |
| 10 | infinity | d10 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | -2.94614E-03 | 1.7993E-03 | -2.51304E-04 | 7.35198E-05 |
| 2 | 0 | -2.03793E-02 | 6.40211E-03 | -1.33303E-02 | 1.49379E-03 |
| 3 | -0.336534 | -4.43602E-03 | -3.14828E-02 | 4.00059E-03 | -5.96606E-02 |
| 4 | -3.4072 | 2.60252E-03 | -2.33845E-02 | -4.37045E-02 | -1.03127E-02 |
| 5 | 0 | 1.31225E-01 | -9.00002E-02 | 1.97618E-03 | 1.54858E-01 |
| 6 | 0 | 2.07066E-01 | 3.84006E-02 | -2.32683E-03 | 2.26322E-01 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1.81 | mm | 0.00724 | printed | Embodiment 3, tables 5 and 6 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 0.866383 | mm | 0.03 | printed | Embodiment 3, tables 5 and 6 in text.md |
| f_2 | focal length | position 2 | 2.53 | mm | 0.0101 | printed | Embodiment 3, tables 5 and 6 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 0.866383 | mm | 0.03 | printed | Embodiment 3, tables 5 and 6 in text.md |
| f_3 | focal length | position 3 | 4.46 | mm | 0.0178 | printed | Embodiment 3, tables 5 and 6 in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 0.866383 | mm | 0.03 | printed | Embodiment 3, tables 5 and 6 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The stop lies on a lens face.
- The conic constant of surface 4 is printed -0.340720. With it the light on the axis is spread by
  0.9 to 1.9 mm. With -3.40720, and with no other single change, it is sharp (0.03 to 0.1 mm), so
  this value is used.
- The table was read by an AI from the text of the patent and traced before it was taken.
