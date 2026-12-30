# Retrofocus wide-angle lens, 9 elements, 1 mm, f/2.87

- lens: US5805349A/embodiment-4
- source: US5805349A
- example: Fourth Embodiment in text.md
- type: camera lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 1 to 1.0086
- f_number: 2.87
- half_field_deg: 52.75
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Nikon Corporation from the patent "Retrofocus type lens". It has 9 elements and 1
aspheric surface. The focal length is 1 to 1.0086 mm at f/2.87, with a half field of 52.75 degrees.
The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 10.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | object distance | F-number | half field (deg) | d6 | d9 | d16 |
|---|---|---|---|---|---|---|---|
| 1 | 1 | infinity | 2.87 | 52.75 | 1.13372 | 0.16119 | 2.3133 |
| 2 | 1.0021 | 39.4722 | not given | not given | 1.12045 | 0.14792 | 2.339838 |
| 3 | 1.0086 | 9.4891 | not given | not given | 1.08026 | 0.10773 | 2.420204 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 10.1795 | 0.1269 | 1.796681 / 45.37 | element 1 |
| 2 | 0.7688 | 0.7463 | air | asphere |
| 3 | 5.5736 | 0.1343 | 1.772789 / 49.45 | element 2 |
| 4 | 2.0069 | 0.2353 | air |  |
| 5 | 2.1049 | 0.4104 | 1.79504 / 28.56 | element 3 |
| 6 | -6.5537 | d6 | air |  |
| 7 | 1.3145 | 0.3511 | 1.4645 / 65.77 | element 4 |
| 8 | -1.0293 | 0.1088 | 1.796681 / 45.37 | element 5 |
| 9 | -9.8784 | d9 | air |  |
| 10 | infinity | 0.1 | air | stop |
| 11 | 7.4363 | 0.3723 | 1.796681 / 45.37 | element 6 |
| 12 | 1.2189 | 0.2985 | 1.51823 / 58.9 | element 7 |
| 13 | -1.4851 | 0.0075 | air |  |
| 14 | 3.0371 | 0.0746 | 1.80384 / 33.89 | element 8 |
| 15 | 1.1072 | 0.3298 | 1.48749 / 70.41 | element 9 |
| 16 | -2.4042 | d16 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -0.6653 | -8.1825E-02 | -1.9856E-02 | -6.1216E-03 | -1.1427E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.004 | printed | Fourth Embodiment in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 2.3133 | mm | 0.004 | printed | Fourth Embodiment in text.md |
| magnification_2 | magnification | position 2 | -0.025 |  | 0.0004 | printed | Fourth Embodiment in text.md |
| magnification_3 | magnification | position 3 | -0.1 |  | 0.0006 | printed | Fourth Embodiment in text.md |
| image_2 | image distance from the last surface | position 2 | 2.33984 | mm | 0.003 | printed | Fourth Embodiment in text.md |
| image_3 | image distance from the last surface | position 3 | 2.42021 | mm | 0.003 | printed | Fourth Embodiment in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent gives all lengths for the focal length 1. They are kept here, read as mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
