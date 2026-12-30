# Zoom lens, 4 elements, 2.2 to 4.4 mm, f/2.88 to 3.9

- lens: US7068447B2/embodiment-2
- source: US7068447B2
- example: Embodiment 2, table 2 in text.md
- type: zoom lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 2.2 to 4.4
- f_number: 2.88 to 3.9
- half_field_deg: 36.9 to 20.6
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Sony Corporation from the patent "Imaging lens". It has 4 elements and 5 aspheric
surfaces. The focal length is 2.2 to 4.4 mm at f/2.88 to 3.9, with a half field of 36.9 to 20.6
degrees. The table gives 3 positions.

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

| position | focal length | d2 | d6 | d8 | d10 | F-number | half field (deg) |
|---|---|---|---|---|---|---|---|
| 1 | 2.2 | 2 | 0.5 | 0.5 | 1.41 | 2.88 | 36.9 |
| 2 | 3.1 | 1.33 | 0.58 | 1.09 | 1.41 | not given | not given |
| 3 | 4.4 | 0.71 | 0.87 | 1.42 | 1.41 | 3.9 | 20.6 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.80339 | 0.6 | 1.755 / 45.6 | element 1, asphere |
| 2 | 0.75337 | d2 | air | asphere |
| 3 | infinity | 0.2 | air | stop |
| 4 | 1.82154 | 1.2 | 1.806 / 40.9 | element 2, asphere |
| 5 | -1.3 | 0.5 | 1.839 / 23.9 | element 3 |
| 6 | -2.40189 | d6 | air | asphere |
| 7 | -1.32327 | 0.5 | 1.839 / 23.9 | element 4 |
| 8 | -3.0371 | d8 | air | asphere |
| 9 | infinity | 0.5 | 1.517 / 64.2 | plate |
| 10 | infinity | d10 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -2.8657 | 6.8484E-03 | -1.5907E-02 | 2.3924E-03 | 6.707E-04 |
| 2 | -0.5431 | -1.3782E-01 | 9.4883E-02 | -3.1155E-01 | 1.2776E-01 |
| 4 | 0.2725 | -1.7234E-02 | -2.6044E-02 | 2.2771E-03 | 6.0925E-03 |
| 6 | 1.1227 | 7.3109E-03 | -2.4448E-03 | -8.073E-04 | 1.0818E-02 |
| 8 | 0 | 6.8306E-02 | -6.2714E-02 | 1.9354E-01 | -1.291E-01 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 2.2 | mm | 0.0088 | printed | Embodiment 2, table 2 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 1.41 | mm | 0.2 | printed | Embodiment 2, table 2 in text.md |
| f_2 | focal length | position 2 | 3.1 | mm | 0.0124 | printed | Embodiment 2, table 2 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 1.41 | mm | 0.2 | printed | Embodiment 2, table 2 in text.md |
| f_3 | focal length | position 3 | 4.4 | mm | 0.0176 | printed | Embodiment 2, table 2 in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 1.41 | mm | 0.2 | printed | Embodiment 2, table 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- F-number and half field at both ends are told in the text.
- The coefficient a4 of surface 6 is printed 7.3109000, a thousand times too large for this lens. It
  is taken as 0.0073109; then the light comes together at all three positions.
- The table was read by an AI from the text of the patent and traced before it was taken.
