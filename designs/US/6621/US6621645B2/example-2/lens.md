# Wide-angle lens, 14 elements, 13.39818 to 13.433 mm, f/2.89

- lens: US6621645B2/example-2
- source: US6621645B2
- example: Example 2, in text.md
- type: wide-angle lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 4
- object: finite
- focal_length_mm: 13.39818 to 13.433
- f_number: 2.89
- half_field_deg: 59.45
- wavelength_um: 0.5876
- reading: AI

## Description

A wide-angle lens by Nikon Corporation from the patent "Super wide-angle lens and photographing apparatus
having the same". It has 14 elements and 2 aspheric surfaces. The focal length is 13.39818 to 13.433
mm at f/2.89, with a half field of 59.45 degrees. The table gives 4 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 18.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | magnification | object distance | F-number | half field (deg) | d12 | d17 | d24 |
|---|---|---|---|---|---|---|---|---|
| 1 | 13.39818 | not given | infinity | 2.89 | 59.45 | 6.97454 | 3.66079 | 38.02528 |
| 2 | 13.433 | -0.03333 | 387.5292 | not given | not given | 6.72518 | 3.41143 | 38.524 |
| 3 | 13.419 | -0.1 | 118.8044 | not given | not given | 6.69378 | 2.53774 | 39.42909 |
| 4 | 13.428 | -0.23152 | 42.7863 | not given | not given | 6.43616 | 0.96888 | 41.25557 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 80.5145 | 2 | 1.772789 / 49.45 | element 1 |
| 2 | 21.2709 | 8.6441 | air |  |
| 3 | 26.8136 | 2.4 | 1.796681 / 45.37 | element 2, asphere |
| 4 | 12.4522 | 9.2092 | air | asphere |
| 5 | 36.2138 | 2.5 | 1.772789 / 49.45 | element 3 |
| 6 | 25.4097 | 3.0282 | air |  |
| 7 | 38.3479 | 12.001 | 1.58144 / 40.76 | element 4 |
| 8 | -16.9894 | 1.85 | 1.7725 / 49.61 | element 5 |
| 9 | 18.3548 | 8 | 1.6727 / 32.17 | element 6 |
| 10 | -1535.8467 | 0.1 | air |  |
| 11 | 38.7424 | 4 | 1.60342 / 38.02 | element 7 |
| 12 | -148.7969 | d12 | air |  |
| 13 | -42.3829 | 2.7 | 1.48749 / 70.41 | element 8 |
| 14 | -24.5665 | 0.1 | air |  |
| 15 | 21.7191 | 6 | 1.49782 / 82.52 | element 9 |
| 16 | -18.0871 | 5 | 1.840421 / 43.35 | element 10 |
| 17 | 214.6171 | d17 | air |  |
| 18 | infinity | 1 | air | stop |
| 19 | 468.2634 | 8 | 1.748099 / 52.3 | element 11 |
| 20 | 23.6125 | 5.5 | 1.48749 / 70.41 | element 12 |
| 21 | -16.2338 | 0.1 | air |  |
| 22 | 78.8775 | 5.4206 | 1.49782 / 82.52 | element 13 |
| 23 | -13.6227 | 1 | 1.796681 / 45.37 | element 14 |
| 24 | -50.395 | d24 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|---|
| 3 | -0.0215 | -1.3556E-05 | 3.2774E-07 | -1.6952E-09 | -2.3641E-12 | -1.5471E-16 | -2.5927E-18 | 5.8654E-21 |
| 4 | -1.2302 | 1.0414E-05 | -1.0143E-05 | 1.1316E-07 | 8.58736E-10 | 2.3876E-12 | -4.1649E-15 | 3.1478E-18 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 13.39818 | mm | 0.0536 | printed | Example 2, in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 38.02528 | mm | 0.08038908 | printed | Example 2, in text.md |
| bf_2 | paraxial image from the last surface | position 2 | 38.524 | mm | 0.006 | printed | Example 2, in text.md |
| m_2 | magnification | position 2 | -0.03333 |  | 0.00016665 | printed | Example 2, in text.md |
| bf_3 | paraxial image from the last surface | position 3 | 39.42909 | mm | 0.006 | printed | Example 2, in text.md |
| m_3 | magnification | position 3 | -0.1 |  | 0.0005 | printed | Example 2, in text.md |
| bf_4 | paraxial image from the last surface | position 4 | 41.25557 | mm | 0.006 | printed | Example 2, in text.md |
| m_4 | magnification | position 4 | -0.23152 |  | 0.0011576 | printed | Example 2, in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table prints the largest useful radius of surface 4: 17.78 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
