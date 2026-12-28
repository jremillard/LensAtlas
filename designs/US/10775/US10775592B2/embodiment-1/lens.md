# Miniature camera lens, 6 elements, 4.176 mm, f/1.9

- lens: US10775592B2/embodiment-1
- source: US10775592B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.176
- f_number: 1.9
- half_field_deg: 40.06
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Optics Solutions Pte. Ltd. from the patent "Camera optical lens". It
has 6 elements and 12 aspheric surfaces. The focal length is 4.176 mm at f/1.9, with a half field of
40.06 degrees.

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
- Half field: 40.065 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.2 | air | stop in the patent, stop |
| 2 | 2.511 | 0.358 | 1.7559 / 36.43 | 1 in the patent, element 1, asphere |
| 3 | 2.776 | 0.052 | air | 2 in the patent, asphere |
| 4 | 3.413 | 0.572 | 1.6089 / 70 | 3 in the patent, element 2, asphere |
| 5 | 21.435 | 0.05 | air | 4 in the patent, asphere |
| 6 | 5.961 | 0.277 | 1.597 / 24.97 | 5 in the patent, element 3, asphere |
| 7 | 2.791 | 0.216 | air | 6 in the patent, asphere |
| 8 | 5.724 | 0.339 | 1.7577 / 70 | 7 in the patent, element 4, asphere |
| 9 | -135.669 | 0.601 | air | 8 in the patent, asphere |
| 10 | -2.768 | 0.254 | 1.5309 / 40 | 9 in the patent, element 5, asphere |
| 11 | -7.365 | 0.312 | air | 10 in the patent, asphere |
| 12 | 1.201 | 0.875 | 1.578 / 50.98 | 11 in the patent, element 6, asphere |
| 13 | 1.184 | 0.632 | air | 12 in the patent, asphere |
| 14 | infinity | 0.21 | 1.5168 / 64.17 | 13 in the patent |
| 15 | infinity | 0.629 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.36566 | -1.3206249E-02 | 4.42317E-03 | -1.3738732E-02 | 1.4166202E-02 | -9.815927E-03 | 4.024012E-03 | -8.97132E-04 |
| 3 | 3.3014 | -2.3390519E-02 | -4.7670469E-02 | 3.654063E-02 | 3.393801E-03 | -1.4775662E-02 | 3.182992E-03 | -1.002759E-03 |
| 4 | 4.87 | 1.502365E-02 | -4.2732398E-02 | 1.449996E-03 | 4.2922884E-02 | -2.2732421E-02 | -2.5338E-04 | -5.50475E-04 |
| 5 | 258.07 | -1.7345877E-02 | 8.637415E-03 | -1.2394814E-01 | 7.8436355E-02 | 1.621613E-02 | -1.4802148E-02 | -3.20704E-04 |
| 6 | 17.872 | -1.1326764E-01 | 3.590269E-03 | -3.9200978E-02 | -3.4361588E-02 | 8.5975515E-02 | -3.0900235E-02 | 8.80627E-04 |
| 7 | -27.155 | -1.0066123E-02 | 3.1535269E-02 | -1.4137318E-01 | 1.9817948E-01 | -1.2713647E-01 | 3.2183359E-02 | -1.186433E-03 |
| 8 | -89.955 | -2.6758034E-02 | -6.069638E-03 | 6.910686E-02 | -5.9903257E-02 | -2.042807E-03 | 2.6324053E-02 | -1.0210733E-02 |
| 9 | -325.16 | -1.204298E-02 | -7.357625E-02 | 1.2825254E-01 | -9.6965046E-02 | 4.1562868E-02 | -7.498957E-03 | -2.62739E-04 |
| 10 | -31.911 | 9.7718729E-02 | -3.0023557E-01 | 3.9650595E-01 | -4.3652248E-01 | 3.0542708E-01 | -1.1616865E-01 | 1.7824116E-02 |
| 11 | 12.171 | -1.476756E-01 | 2.1034113E-01 | -2.6176835E-01 | 1.7489919E-01 | -6.5055121E-02 | 1.27E-02 | -9.57E-04 |
| 12 | -5.2592 | -1.476756E-01 | 2.8865624E-02 | -3.554004E-03 | 3.04724E-05 | 4.48E-05 | 2.55E-06 | -1.02E-06 |
| 13 | -3.9055 | -1.2132815E-01 | 1.7691577E-02 | -2.747528E-03 | 1.78282E-04 | 2.29E-06 | -7.32E-07 | 1.59E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.176 | mm | 0.0167 | printed | TABLE-US-00001 or the text next to it |
| ih | image height of the chief ray, magnitude | 40.065 deg | 3.512 | mm | 0.0702 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
- **Doubtful value** `ih` (calculated 3.22104): the printed height is that without distortion.
- The patent prints the same A4 for surfaces 11 and 12, as in 48 other lenses of this company. One
  of the two is probably a copying mistake, so rays far from the axis cannot be trusted.
