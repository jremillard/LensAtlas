# Infrared lens, 5 elements, 3.41 mm, f/1.12

- lens: US11899172B2/embodiment-7
- source: US11899172B2
- example: Embodiment 7, TABLE-US-00018 in text.md
- type: infrared lens
- elements: 5
- surfaces: even asphere
- materials: constant index
- configurations: 1
- object: finite
- focal_length_mm: 3.41
- f_number: 1.12
- half_field_deg: 39
- wavelength_um: 0.94
- reading: program

## Description

An infrared lens by LARGAN PRECISION CO., LTD. from the patent "Imaging optical lens assembly
including five lenses +−++−, −++−, −−++−, +−+++, +++−+, +−+−+, +−+−−, or −++−+ of refractive powers,
imaging apparatus and electronic device". It has 5 elements and 10 aspheric surfaces. The focal
length is 3.41 mm at f/1.12, with a half field of 39 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Materials are the refractive index at 0.94 um.
- The Abbe number is the one the patent prints, for the d line. No expected value depends on it.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 350 from surface 1.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 39.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -1.971 | 0.33 | 1.64 / 19.5 | element 1, asphere |
| 2 | -1.676 | 0.03 | air | asphere |
| 3 | 2.198 | 0.58 | 1.64 / 19.5 | element 2, asphere |
| 4 | 1.802 | 0.181 | air | asphere |
| 5 | infinity | 0.64 | air | stop |
| 6 | 3.07 | 1.018 | 1.64 / 19.5 | element 3, asphere |
| 7 | -9.182 | 0.86 | air | asphere |
| 8 | -0.99 | 0.37 | 1.64 / 19.5 | element 4, asphere |
| 9 | -1.202 | -0.138 | air | asphere |
| 10 | infinity | 0.181 | air |  |
| 11 | 1.472 | 0.52 | 1.64 / 19.5 | element 5, asphere |
| 12 | 1.366 | 0.847 | air | asphere |
| 13 | infinity | 0.21 | 1.508 / 64.2 |  |
| 14 | infinity | 0.151 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -6.4309 | 2.9576E-02 | -1.7964E-02 | 2.8641E-02 | -1.7118E-02 | 5.4594E-03 | -9.7196E-04 | 9.0565E-05 |
| 2 | -4.975 | 5.3785E-02 | -5.041E-02 | 8.1873E-02 | -6.8632E-02 | 3.6945E-02 | -1.2491E-02 | 2.4029E-03 |
| 3 | -15.26 | 9.7342E-02 | -1.3748E-01 | 1.5318E-01 | -1.1831E-01 | 5.9919E-02 | -1.9072E-02 | 3.4528E-03 |
| 4 | -9.5622 | -3.4824E-02 | 2.7714E-02 | -3.673E-02 | 3.0722E-02 | -1.704E-02 | 5.7782E-03 | -1.0799E-03 |
| 6 | 1.4268 | -1.8778E-02 | -8.6802E-03 | 1.3073E-02 | -1.7992E-02 | 1.2559E-02 | -5.3583E-03 | 1.2156E-03 |
| 7 | -14.659 | -1.6195E-02 | 6.992E-03 | -1.8484E-02 | 1.3434E-02 | -6.3446E-03 | 2.0563E-03 | -3.9796E-04 |
| 8 | -1.0003 | 2.2166E-01 | -4.5207E-01 | 4.9657E-01 | -2.462E-01 | 4.1382E-02 | 1.328E-02 | -7.9168E-03 |
| 9 | -1 | 2.7227E-04 | 7.3756E-02 | -1.746E-01 | 2.3953E-01 | -1.6051E-01 | 6.0227E-02 | -1.315E-02 |
| 11 | -1.6752 | -2.4297E-01 | 2.2265E-01 | -1.6397E-01 | 8.6151E-02 | -3.1227E-02 | 7.5284E-03 | -1.1452E-03 |
| 12 | -0.73802 | -2.3959E-01 | 1.4912E-01 | -8.4888E-02 | 3.4791E-02 | -9.9351E-03 | 1.8991E-03 | -2.3117E-04 |

| surface | A18 | A20 |
|---|---|---|
| 1 | -3.4952E-06 | 0 |
| 2 | -1.9756E-04 | 0 |
| 3 | -2.7295E-04 | 0 |
| 4 | 8.4089E-05 | 0 |
| 6 | -1.0832E-04 | 0 |
| 7 | 3.4339E-05 | 0 |
| 8 | 1.4913E-03 | -1.0293E-04 |
| 9 | 1.5719E-03 | -7.9792E-05 |
| 11 | 9.8971E-05 | -3.6851E-06 |
| 12 | 1.6176E-05 | -4.9648E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.41 | mm | 0.0136 | printed | TABLE-US-00018 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 12.16 | mm | 0.0973 | printed | TABLE-US-00018 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -36.36 | mm | 0.291 | printed | TABLE-US-00018 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 3.71 | mm | 0.0297 | printed | TABLE-US-00018 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -27.26 | mm | 0.218 | printed | TABLE-US-00018 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 32.61 | mm | 0.261 | printed | TABLE-US-00018 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and corrected: wavelength.
- **Doubtful value** `f_element4` (calculated -27.5011): printed f4 -27.26 is about 1% off the value
  from the printed radii, thickness and index (-27.50).
