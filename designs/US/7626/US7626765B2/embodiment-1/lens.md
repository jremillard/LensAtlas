# Zoom lens, 10 elements, 5.45 mm, f/3.59

- lens: US7626765B2/embodiment-1
- source: US7626765B2
- example: Embodiment 1 in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.45
- f_number: 3.59
- half_field_deg: 34.67
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Tamron Co., Ltd. from the patent "Bent zoom lens". It has 10 elements and 7 aspheric
surfaces. The focal length is 5.45 mm at f/3.59, with a half field of 34.67 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 14, as in the Zemax file.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 34.67 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 45.593 | 0.5 | 1.95825 / 17.8 | element 1 |
| 2 | 8.88 | 1.55 | air |  |
| 3 | infinity | 7 | 1.77621 / 49.4 |  |
| 4 | infinity | 0.679 | air |  |
| 5 | 10.595 | 2.021 | 1.62518 / 58 | element 2, asphere |
| 6 | -12.565 | 0.5 | air | asphere |
| 7 | -52.549 | 0.45 | 1.88815 / 40.6 | element 3 |
| 8 | 6.331 | 0.897 | air |  |
| 9 | -7.298 | 0.821 | 1.83944 / 42.5 | element 4 |
| 10 | 8.206 | 1.566 | 1.93323 / 20.7 | element 5 |
| 11 | -13.514 | 6.172 | air |  |
| 12 | 6.674 | 1.256 | 1.83972 / 37 | element 6, asphere |
| 13 | 52.624 | 1.051 | air | asphere |
| 14 | infinity | 1.25 | air | stop |
| 15 | 8.344 | 3.001 | 1.62518 / 58 | element 7, asphere |
| 16 | -3.512 | 0.45 | 1.93323 / 20.7 | element 8 |
| 17 | -47.631 | 1.217 | air |  |
| 18 | -7.024 | 0.45 | 1.91048 / 31.1 | element 9 |
| 19 | 80.101 | 4.521 | air |  |
| 20 | 12.341 | 2.847 | 1.52752 / 55.5 | element 10, asphere |
| 21 | -6.728 | 4.752 | air | asphere |
| 22 | infinity | 1 | 1.51872 / 64 |  |
| 23 | infinity | 1.12 | air |  |
| 24 | infinity | 0.5 | 1.51872 / 64 |  |
| 25 | infinity | 0.99 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 5 | 0 | -2.30888E-04 | 1.72057E-05 | -1.49918E-06 | 5.31091E-08 |
| 6 | 0 | 7.08552E-05 | 1.56575E-05 | -1.39612E-06 | 5.22513E-08 |
| 12 | 0 | 1.98162E-04 | -6.26406E-05 | 8.67832E-06 | -7.28855E-07 |
| 13 | 0 | 2.07667E-04 | -7.78952E-05 | 9.88382E-06 | -8.47241E-07 |
| 15 | 0 | 8.23225E-06 | -1.35468E-05 | 4.36764E-06 | -3.74537E-08 |
| 20 | 0 | -1.0171E-03 | 2.42048E-05 | -4.53297E-06 | 1.41064E-07 |
| 21 | 0 | 1.36071E-04 | 3.74722E-05 | -4.34072E-06 | 1.04313E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.45 | mm | 0.0218 | printed | the lens table of Embodiment 1 |
| bf | paraxial focus from the last surface of the table |  | 0.99 | mm | 0.006 | printed | the lens table of Embodiment 1 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A program found the lens in the text of the patent with the help of the Zemax file
  `US07626765-1.ZMX` from the page [zooms](https://www.lens-designs.com/photographic-zooms) of
  lens-designs.com by Daniel J. Reiley, downloaded 2026-12-28. See NOTICE.md. All numbers in this
  file are the printed ones. The printed focal length follows from them.
- The text prints the radius of surface 16 with the other sign. With the sign used here, which is
  that of the Zemax file, the printed focal length follows.
- **Doubtful values:** the table gives other values than these: `bf` (calculated 0.973178). A number
  in the table or the printed value may be misprinted, or it is rounded differently.
- This is a zoom lens. Only one position is given here, that of the Zemax file; the patent prints
  the spaces of the others.
- Index: the patent says that the index is at the d line, but 9 of the 10 materials are known
  glasses or plastics that have this index at the e line (546.1 nm), and none fits the d line. For
  example, 1.51872 is the glass or plastic with 1.51680 at the d line. So the line named in the
  patent is probably wrong. It is kept here as printed.
