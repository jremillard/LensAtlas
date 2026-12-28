# Zoom lens, 6 elements, 4.41 to 20.77 mm, f/2.51 to 6.09

- lens: US7957070B2/embodiment-5
- source: US7957070B2
- example: Embodiment 5, TABLE-US-00013 in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.41 to 20.77
- f_number: 2.51 to 6.09
- half_field_deg: 42.91 to 10.63
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Sony Corporation from the patent "Zoom lens and imaging apparatus". It has 6 elements
and 7 aspheric surfaces. The focal length is 4.41 to 20.77 mm at f/2.51 to 6.09, with a half field
of 42.91 to 10.63 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 5 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d4 | d10 | d12 |
|---|---|---|---|---|---|---|
| 1 | 4.41 | 2.51 | 42.91 | 15.782 | 4.6 | 2.013 |
| 2 | 9.57 | 3.59 | 22.17 | 5.332 | 9.75 | 2.349 |
| 3 | 20.77 | 6.09 | 10.63 | 0.88 | 21.886 | 1.9 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 51.004 | 1 | 1.85135 / 40.105 | element 1, asphere |
| 2 | 5.314 | 1.785 | air | asphere |
| 3 | 9.137 | 1.561 | 2.00178 / 19.3 | element 2, asphere |
| 4 | 15.749 | d4 | air |  |
| 5 | infinity | 0 | air | stop |
| 6 | 6 | 1.598 | 1.58247 / 56.335 | element 3, asphere |
| 7 | -15.365 | 0.1 | air | asphere |
| 8 | 8.026 | 1.533 | 1.87104 / 41.305 | element 4 |
| 9 | -9.264 | 0.4 | 1.71899 / 28.695 | element 5 |
| 10 | 3.497 | d10 | air |  |
| 11 | 70.076 | 1.638 | 1.69362 / 50.541 | element 6, asphere |
| 12 | -13.716 | d12 | air | asphere |
| 13 | infinity | 0.3 | 1.5168 / 64.198 |  |
| 14 | infinity | 0.72 | air |  |
| 15 | infinity | 0.5 | 1.56883 / 56.044 |  |
| 16 | infinity | 0.6 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 20 | -3.82228E-04 | 1.611E-05 | -2.86224E-07 | 1.83919E-09 |
| 2 | -0.630061 | -1.87645E-04 | 4.09565E-06 | 9.01119E-07 | -2.0778E-08 |
| 3 | 0.582719 | 4.08756E-05 | -1.05486E-05 | 3.81277E-07 | -5.90413E-09 |
| 6 | 0.742552 | -1.88762E-03 | -1.08777E-04 | -1.38619E-06 | -1.22583E-06 |
| 7 | -18.9121 | -1.03424E-03 | -5.42931E-05 | -6.62005E-06 | -4.42598E-07 |
| 11 | -20 | -2.23021E-04 | -1.91394E-05 | 2.70836E-06 | -5.95498E-08 |
| 12 | 4.10525 | 5.73254E-04 | -5.25225E-05 | 4.53761E-06 | -8.8555E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.41 | mm | 0.0176 | printed | TABLE-US-00013 or the text next to it |
| f_2 | focal length | position 2 | 9.57 | mm | 0.0383 | printed | TABLE-US-00013 or the text next to it |
| f_3 | focal length | position 3 | 20.77 | mm | 0.0831 | printed | TABLE-US-00013 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
