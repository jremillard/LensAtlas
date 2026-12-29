# Zoom lens, 13 elements, 4.79 to 22.71 mm, f/3.78 to 4.52

- lens: US8254035B2/embodiment-1
- source: US8254035B2
- example: Embodiment 1 in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.79 to 22.71
- f_number: 3.78 to 4.52
- half_field_deg: 38.28 to 8.65
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Sony Corporation from the patent "Zoom lens and image-capture device". It has 13
elements and 7 aspheric surfaces. The focal length is 4.79 to 22.71 mm at f/3.78 to 4.52, with a
half field of 38.28 to 8.65 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 17, as in the Zemax file.
- F-number: not given for every position. No expected value depends on it. Use F/4 for drawings.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d7 | d14 | d17 | d20 |
|---|---|---|---|---|---|---|---|
| 1 | 4.79 | 3.78 | 38.28 | 0.458 | 12.634 | 5.828 | 0.532 |
| 2 | 10.87 | not given | 17.68 | 8.149 | 4.953 | 3.443 | 2.811 |
| 3 | 22.71 | 4.52 | 8.65 | 12.874 | 0.5 | 1 | 5.065 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 37.361 | 0.5 | 2.00069 / 25.46 | element 1 |
| 2 | 9.769 | 2.151 | air |  |
| 3 | 40000 | 4.775 | 1.525 / 56.2 | element 2, asphere |
| 4 | infinity | 4.775 | 1.525 / 56.2 | element 3 |
| 5 | -24.613 | 0.2 | air | asphere |
| 6 | 16.5 | 2.23 | 1.59201 / 67.02 | element 4, asphere |
| 7 | -27.652 | d7 | air | asphere |
| 8 | 32.045 | 0.419 | 1.90366 / 31.32 | element 5 |
| 9 | 7.256 | 0.868 | air |  |
| 10 | -88.8 | 0.3 | 1.6935 / 53.34 | element 6 |
| 11 | 7.312 | 1.124 | 1.94595 / 17.98 | element 7 |
| 12 | 127 | 0.44 | air |  |
| 13 | -11.235 | 0.473 | 1.7552 / 27.53 | element 8 |
| 14 | 83.425 | d14 | air |  |
| 15 | 14.44 | 1.894 | 1.6935 / 53.2 | element 9, asphere |
| 16 | -21.724 | 0.2 | air | asphere |
| 17 | infinity | d17 | air | stop |
| 18 | 10.628 | 3.179 | 1.59201 / 67.02 | element 10, asphere |
| 19 | -5.5 | 0.57 | 1.8061 / 33.27 | element 11 |
| 20 | -10.53 | d20 | air |  |
| 21 | 31.383 | 0.387 | 2.00069 / 25.46 | element 12 |
| 22 | 5.624 | 1.991 | air |  |
| 23 | 11.135 | 1.79 | 1.497 / 81.61 | element 13 |
| 24 | -45.327 | 5.735 | air |  |
| 25 | infinity | 0.3 | 1.523 / 58.6 |  |
| 26 | infinity | 2.35 | air |  |
| 27 | infinity | 0.5 | 1.55671 / 58.56 |  |
| 28 | infinity | 0.6 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | -3.2755 | 1.57343E-04 | -1.04566E-06 | 1.48855E-08 | -2.69615E-10 |
| 5 | -7.35104 | 2.63614E-04 | -3.04861E-06 | -1.35431E-07 | 1.52047E-09 |
| 6 | 1.47213 | 4.90784E-05 | 1.72603E-06 | -4.8976E-08 | 2.42631E-11 |
| 7 | 5.47482 | -1.49428E-04 | 8.69062E-06 | -4.42315E-08 | -6.02755E-10 |
| 15 | -16.6603 | 5.77236E-05 | -3.63069E-05 | -8.37823E-07 | -4.90414E-09 |
| 16 | 15.62558 | -3.47778E-04 | -6.95884E-06 | -1.55604E-06 | 3.39121E-08 |
| 18 | -0.94317 | -2.73184E-04 | 6.06674E-06 | -1.79591E-07 | 1.75068E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.79 | mm | 0.0192 | printed | the lens table of Embodiment 1 |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.6 | mm | 0.051 | printed | the lens table of Embodiment 1 |
| f_2 | focal length | position 2 | 10.87 | mm | 0.0435 | printed | the lens table of Embodiment 1 |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.6 | mm | 0.051 | printed | the lens table of Embodiment 1 |
| f_3 | focal length | position 3 | 22.71 | mm | 0.0908 | printed | the lens table of Embodiment 1 |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.6 | mm | 0.051 | printed | the lens table of Embodiment 1 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A program found the lens in the text of the patent with the help of the Zemax file
  `US08254035-1.ZMX` from the page [zooms](https://www.lens-designs.com/photographic-zooms) of
  lens-designs.com by Daniel J. Reiley, downloaded 2026-12-28. See NOTICE.md. All numbers in this
  file are the printed ones. The printed focal length follows from them.
- **Doubtful values:** the table gives other values than these: `f_3` (calculated 22.8143). A number
  in the table or the printed value may be misprinted, or it is rounded differently.
- Field: the plots of the patent are labelled up to these angles.
