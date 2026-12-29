# Miniature camera lens, 5 elements, 3.843 mm

- lens: US9599791B2/example-4
- source: US9599791B2
- example: Example 4, TABLE-US-00007 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.843
- f_number: 2.6
- half_field_deg: 38.3
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging device
provided with the same". It has 5 elements and 10 aspheric surfaces. The focal length is 3.843 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 38.3 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.40487 | 0.5 | 1.54488 / 54.87 | element 1, asphere |
| 2 | 10.64452 | 0.042 | air | asphere |
| 3 | infinity | 0.155 | air | stop |
| 4 | -4.05967 | 0.265 | 1.63351 / 23.63 | element 2, asphere |
| 5 | -25.00949 | 0.446 | air | asphere |
| 6 | -24.63832 | 0.374 | 1.54488 / 54.87 | element 3, asphere |
| 7 | -5.74843 | 0.294 | air | asphere |
| 8 | -2.11713 | 0.757 | 1.54488 / 54.87 | element 4, asphere |
| 9 | -0.95977 | 0.436 | air | asphere |
| 10 | -1.5307 | 0.265 | 1.535 / 56.3 | element 5, asphere |
| 11 | 2.71738 | 0.516 | air | asphere |
| 12 | infinity | 0.221 | 1.51633 / 64.14 |  |
| 13 | infinity | 0.224 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|
| 1 | -4.75808 | 2.4676693E-01 | -5.7779345E-01 | 2.3965663E+00 | -4.8746537E+00 | 4.556933E+00 | -1.6294026E+00 |
| 2 | -4.799522 | -2.3501158E-03 | 1.6685314E-01 | -1.28038E+00 | 2.8342783E+00 | -2.6778318E+00 | 9.2847769E-01 |
| 4 | -17.577209 | 4.6757849E-02 | -3.9904248E-01 | 2.0015108E+00 | -4.4439699E+00 | 5.0320797E+00 | -2.2394281E+00 |
| 5 | 48.358284 | 8.0754528E-02 | -1.1426275E-01 | 1.1423935E+00 | -2.9521539E+00 | 3.655131E+00 | -1.6668081E+00 |
| 6 | -2.2558562 | 9.6517286E-02 | -1.1374725E+00 | 1.9318996E+00 | -1.1635376E+00 | -4.0223493E-01 | 5.0215195E-01 |
| 7 | -6.1741624 | 1.536716E-02 | -6.6291823E-01 | 9.9473283E-01 | -7.3743815E-01 | 2.4841946E-01 | -2.1350083E-02 |
| 8 | 2.3294331 | 9.1614728E-02 | -9.1730629E-01 | 2.0405352E+00 | -2.3699382E+00 | 1.6349665E+00 | -4.8336805E-01 |
| 9 | -2.9000003 | -1.0889964E-01 | -8.7164491E-02 | 2.957076E-01 | -3.5649351E-01 | 2.8163009E-01 | -9.2747862E-02 |
| 10 | -6.7559693 | -3.1006858E-02 | 1.0290361E-01 | -2.3500704E-01 | 1.6803121E-01 | -4.8558591E-02 | 5.4963344E-03 |
| 11 | -12.497464 | -1.1899721E-01 | 2.1097949E-01 | -2.4828746E-01 | 1.5330832E-01 | -4.8572159E-02 | 6.2074606E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.843 | mm | 0.0154 | printed | TABLE-US-00007 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 0.886 | mm | 0.006 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- Field: the plots of the patent are labelled up to this angle.
- Aperture: the plots of the patent are labelled with this F-number.
