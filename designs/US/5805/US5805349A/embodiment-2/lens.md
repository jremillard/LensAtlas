# Retrofocus wide-angle lens, 12 elements, 1 mm, f/2.9

- lens: US5805349A/embodiment-2
- source: US5805349A
- example: Second Embodiment in text.md
- type: camera lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 4
- object: finite
- focal_length_mm: 1 to 1.0193
- f_number: 2.9
- half_field_deg: 52.6
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Nikon Corporation from the patent "Retrofocus type lens". It has 12 elements and 1
aspheric surface. The focal length is 1 to 1.0193 mm at f/2.9, with a half field of 52.6 degrees.
The table gives 4 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 15.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | object distance | F-number | half field (deg) | d9 | d14 | d22 |
|---|---|---|---|---|---|---|---|
| 1 | 1 | infinity | 2.9 | 52.6 | 1.01422 | 0.24836 | 2.31267 |
| 2 | 1.0019 | 38.9426 | not given | not given | 1.00049 | 0.23462 | 2.340378 |
| 3 | 1.0066 | 10.564 | not given | not given | 0.96666 | 0.2008 | 2.410824 |
| 4 | 1.0193 | 3.1013 | not given | not given | 0.87825 | 0.11239 | 2.610354 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.9737 | 0.1269 | 1.840421 / 43.35 | element 1 |
| 2 | 0.8305 | 0.8209 | air | asphere |
| 3 | -13.6526 | 0.1343 | 1.772789 / 49.45 | element 2 |
| 4 | 3.0658 | 0.209 | air |  |
| 5 | 30.6872 | 0.1194 | 1.796681 / 45.37 | element 3 |
| 6 | 1.4953 | 0.3358 | 1.5168 / 64.1 | element 4 |
| 7 | 5.272 | 0.0075 | air |  |
| 8 | 2.4823 | 0.3731 | 1.79504 / 28.56 | element 5 |
| 9 | -3.303 | d9 | air |  |
| 10 | -5.3075 | 0.1642 | 1.48749 / 70.41 | element 6 |
| 11 | -1.7553 | 0.0075 | air |  |
| 12 | 1.4454 | 0.3731 | 1.48749 / 70.41 | element 7 |
| 13 | -1.1881 | 0.1493 | 1.796681 / 45.37 | element 8 |
| 14 | 5.9495 | d14 | air |  |
| 15 | infinity | 0.0746 | air | stop |
| 16 | 4.4468 | 0.4478 | 1.840421 / 43.35 | element 9 |
| 17 | 2.2993 | 0.0597 | air |  |
| 18 | 6.8178 | 0.209 | 1.51823 / 58.9 | element 10 |
| 19 | -1.4444 | 0.0075 | air |  |
| 20 | 4.4145 | 0.0746 | 1.80384 / 33.89 | element 11 |
| 21 | 1.1016 | 0.403 | 1.48749 / 70.41 | element 12 |
| 22 | -2.464 | d22 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -0.5549 | 4.3132E-03 | 2.2542E-02 | -3.9521E-02 | 3.5445E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.004 | printed | Second Embodiment in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 2.31267 | mm | 0.004 | printed | Second Embodiment in text.md |
| magnification_3 | magnification | position 3 | -0.089 |  | 0.000534 | printed | Second Embodiment in text.md |
| image_2 | image distance from the last surface | position 2 | 2.3404 | mm | 0.003 | printed | Second Embodiment in text.md |
| image_3 | image distance from the last surface | position 3 | 2.41084 | mm | 0.003 | printed | Second Embodiment in text.md |
| image_4 | image distance from the last surface | position 4 | 2.61036 | mm | 0.003 | printed | Second Embodiment in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent gives all lengths for the focal length 1. They are kept here, read as mm.
- Some printed magnifications of near positions (-0.025, -0.24295) differ by up to 11 percent from
  the trace; the image distances agree.
- The table was read by an AI from the text of the patent and traced before it was taken.
