# Zoom lens, 8 elements, 25.501 to 99.75 mm, f/3.6 to 5.9

- lens: US6487024B2/example-2
- source: US6487024B2
- example: Example 2, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 9
- object: finite
- focal_length_mm: 25.501 to 99.75
- f_number: 3.6 to 5.9
- half_field_deg: 38.15 to 12.2
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens system and photographic device equipped
therewith". It has 8 elements and 1 aspheric surface. The focal length is 25.501 to 99.75 mm at
f/3.6 to 5.9, with a half field of 38.15 to 12.2 degrees. The table gives 9 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | magnification | object distance | F-number | half field (deg) | d5 | d15 | d16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 29 | not given | infinity | 3.6 | 38.15 | 56.03614 | 0 | 49.60803 |
| 2 | 50 | not given | infinity | not given | not given | 23.44993 | 7.56 | 60.94803 |
| 3 | 99.75 | not given | infinity | 5.9 | 12.2 | 1.00632 | 25.47 | 87.81303 |
| 4 | 27.964 | -0.03333 | 823.8676 | not given | not given | 58.90967 | 0 | 49.60803 |
| 5 | 48.214 | -0.03333 | 1453.8739 | not given | not given | 25.11658 | 7.56 | 60.94803 |
| 6 | 96.187 | -0.03333 | 2946.3889 | not given | not given | 1.84173 | 25.47 | 87.81305 |
| 7 | 25.501 | -0.12347 | 188.7318 | not given | not given | 66.6802 | 0 | 49.60803 |
| 8 | 40.884 | -0.20067 | 203.0289 | not given | not given | 33.48324 | 7.56 | 60.94803 |
| 9 | 66.908 | -0.44176 | 179.6589 | not given | not given | 12.07807 | 25.47 | 87.81302 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 352.5641 | 2 | 1.796681 / 45.37 | element 1 |
| 2 | 24 | 0.2 | 1.55307 / 38.73 | element 2 |
| 3 | 18.1938 | 9.05 | air | asphere |
| 4 | 37.4301 | 6 | 1.805182 / 25.35 | element 3 |
| 5 | 103.4786 | d5 | air |  |
| 6 | 53.1509 | 3.6 | 1.5168 / 64.1 | element 4 |
| 7 | -158.8191 | 0.1 | air |  |
| 8 | 23.5932 | 6.7 | 1.620409 / 60.14 | element 5 |
| 9 | -62.4319 | 1.3 | 1.834 / 37.35 | element 6 |
| 10 | 83.8897 | 2.3 | air |  |
| 11 | infinity | 1.7 | air | stop |
| 12 | 192.7449 | 5.83 | 1.834 / 37.35 | element 7 |
| 13 | 20.1399 | 1.2 | air |  |
| 14 | 34.4818 | 5 | 1.51823 / 58.9 | element 8 |
| 15 | -39.6056 | d15 | air |  |
| 16 | infinity | d16 | air | second, fixed stop, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 3 | -0.4265 | -8.7792E-06 | -1.1664E-08 | -5.2142E-12 | -9.6219E-13 | 2.3945E-16 | -3.4981E-19 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 29 | mm | 0.116 | printed | Example 2, in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 49.60803 | mm | 0.174 | printed | Example 2, in text.md |
| f_2 | focal length | position 2 | 50 | mm | 0.2 | printed | Example 2, in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 60.94803 | mm | 0.3 | printed | Example 2, in text.md |
| f_3 | focal length | position 3 | 99.75 | mm | 0.399 | printed | Example 2, in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 87.81303 | mm | 0.5985 | printed | Example 2, in text.md |
| bf_4 | paraxial image from the last surface | position 4 | 49.60803 | mm | 0.006 | printed | Example 2, in text.md |
| m_4 | magnification | position 4 | -0.03333 |  | 0.00016665 | printed | Example 2, in text.md |
| bf_5 | paraxial image from the last surface | position 5 | 60.94803 | mm | 0.006 | printed | Example 2, in text.md |
| m_5 | magnification | position 5 | -0.03333 |  | 0.00016665 | printed | Example 2, in text.md |
| bf_6 | paraxial image from the last surface | position 6 | 87.81305 | mm | 0.006 | printed | Example 2, in text.md |
| m_6 | magnification | position 6 | -0.03333 |  | 0.00016665 | printed | Example 2, in text.md |
| bf_7 | paraxial image from the last surface | position 7 | 49.60803 | mm | 0.006 | printed | Example 2, in text.md |
| m_7 | magnification | position 7 | -0.12347 |  | 0.00061735 | printed | Example 2, in text.md |
| bf_8 | paraxial image from the last surface | position 8 | 60.94803 | mm | 0.006 | printed | Example 2, in text.md |
| m_8 | magnification | position 8 | -0.20067 |  | 0.00100335 | printed | Example 2, in text.md |
| bf_9 | paraxial image from the last surface | position 9 | 87.81302 | mm | 0.006 | printed | Example 2, in text.md |
| m_9 | magnification | position 9 | -0.44176 |  | 0.0022088 | printed | Example 2, in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
