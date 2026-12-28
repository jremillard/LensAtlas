# Miniature camera lens, 6 elements, 4.268 mm, f/1.9

- lens: US10914918B2/embodiment-3
- source: US10914918B2
- example: Embodiment 3, TABLE-US-00009 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.268
- f_number: 1.9
- half_field_deg: 39.45
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Optics Solutions Pte. Ltd. from the patent "Camera optical lens". It
has 6 elements and 12 aspheric surfaces. The focal length is 4.268 mm at f/1.9, with a half field of
39.45 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 39.45 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.24 | air | stop in the patent, stop |
| 2 | 2.034 | 0.355 | 1.508 / 38 | 1 in the patent, element 1, asphere |
| 3 | 2.158 | 0.101 | air | 2 in the patent, asphere |
| 4 | 4.031 | 0.434 | 2.064 / 55.9 | 3 in the patent, element 2, asphere |
| 5 | 46.229 | 0.043 | air | 4 in the patent, asphere |
| 6 | 6.581 | 0.267 | 1.626 / 23.5 | 5 in the patent, element 3, asphere |
| 7 | 3.072 | 0.369 | air | 6 in the patent, asphere |
| 8 | 9.652 | 0.432 | 1.501 / 55.8 | 7 in the patent, element 4, asphere |
| 9 | -17.407 | 0.561 | air | 8 in the patent, asphere |
| 10 | -3.453 | 0.407 | 1.933 / 21.4 | 9 in the patent, element 5, asphere |
| 11 | -6.075 | 0.29 | air | 10 in the patent, asphere |
| 12 | 1.045 | 0.652 | 1.516 / 55.7 | 11 in the patent, element 6, asphere |
| 13 | 0.949 | 0.612 | air | 12 in the patent, asphere |
| 14 | infinity | 0.21 | 1.517 / 64.17 | 13 in the patent |
| 15 | infinity | 0.609 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.69855 | -3.3424862E-02 | 2.6024485E-02 | -2.6248943E-02 | 8.174993E-03 | -8.518451E-03 | 6.276947E-03 | -1.433715E-03 |
| 3 | 0.36777 | -6.2049227E-02 | -7.0572674E-02 | 4.7162221E-02 | 4.55286E-03 | -1.9432718E-02 | 1.167679E-03 | 2.994674E-03 |
| 4 | -2.3011 | 1.2571486E-02 | -4.3570359E-02 | -8.692815E-03 | 4.0452261E-02 | -2.1044006E-02 | 1.963022E-03 | 3.24387E-04 |
| 5 | 1200.3 | 5.897362E-03 | 1.7846305E-02 | -1.2089097E-01 | 7.409016E-02 | 1.27961E-02 | -1.5086352E-02 | 1.203787E-03 |
| 6 | 22.315 | -8.5503956E-02 | 1.2307141E-02 | -4.842708E-02 | -3.5032002E-02 | 8.7350239E-02 | -3.0489158E-02 | 6.04501E-04 |
| 7 | -15.366 | -3.3475179E-02 | 3.7943745E-02 | -1.1665501E-01 | 1.9048649E-01 | -1.3267977E-01 | 3.3475503E-02 | -3.75098E-04 |
| 8 | -92.894 | -2.7608595E-02 | -9.993303E-03 | 7.1174015E-02 | -5.3044127E-02 | -1.264919E-03 | 2.3280994E-02 | -8.988891E-03 |
| 9 | 70.268 | -2.4062707E-02 | -6.7814956E-02 | 1.2764173E-01 | -9.7485364E-02 | 4.3147186E-02 | -5.989696E-03 | -8.37392E-04 |
| 10 | -10.104 | 1.2289089E-01 | -2.8174385E-01 | 3.890459E-01 | -4.372819E-01 | 3.054274E-01 | -1.1632907E-01 | 1.7884897E-02 |
| 11 | -72.691 | -1.0112739E-01 | 2.0814729E-01 | -2.6240264E-01 | 1.7465538E-01 | -6.5164642E-02 | 1.27E-02 | -9.9E-04 |
| 12 | -5.5922 | -1.0112739E-01 | 2.9005557E-02 | -3.610528E-03 | 1.77218E-05 | 4.35E-05 | 2.7E-06 | -8.52E-07 |
| 13 | -4.3663 | -1.24741E-01 | 1.7481343E-02 | -2.691505E-03 | 1.84479E-04 | 2.58E-06 | -7.11E-07 | -8.93E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.268 | mm | 0.0171 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
- The patent prints the same A4 for surfaces 11 and 12, as in 48 other lenses of this company. One
  of the two is probably a copying mistake, so rays far from the axis cannot be trusted.
