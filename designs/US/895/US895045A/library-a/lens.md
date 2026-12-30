# Camera lens, 4 elements, 100 mm, f/12.5

- lens: US895045A/library-a
- source: US895045A
- example: LensLibrary design 895045a
- type: camera lens
- elements: 4
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 12.5
- half_field_deg: 30
- wavelength_um: 0.4861327, 0.5875618, 0.6562725
- reading: LensLibrary

## Description

An early anastigmat by Paul Rudolph of Zeiss, from the patent "TEXT NOT AVAILABLE".

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z.
- Semi-diameters are those of the Zemax file. They only limit rays where the remarks say so.

## System

- Object at infinity.
- Stop: surface 4.
- F-number 12.5 (focal length divided by entrance pupil diameter).
- Fields, field angle in deg, in y: 0, 20, 30.
- Wavelengths: 0.4861327, 0.5875618, 0.6562725 um. The main one is 0.5875618 um.
- Rays are aimed at the stop, so its paraxial size is filled for every field.
- Image: surface 8, plane.

## Prescription

| surface | radius | thickness | material | semi-diameter | remarks |
|---|---|---|---|---|---|
| 1 | 17.5 | 2.9 | 1.6489 / 25.45 | 6.102 |  |
| 2 | 5.8 | 1.3 | 1.6031 / 28.99 | 4.283 |  |
| 3 | 18.6 | 1.5 | air | 4.322 |  |
| 4 | infinity | 1.5 | air | 3.675 | stop |
| 5 | -12.8 | 1.1 | 1.5154 / 42.55 | 4.22 |  |
| 6 | 18.6 | 1.8 | 1.6112 / 41.32 | 5.757 |  |
| 7 | -14.3 | 98.28319721 | air | 5.628 | to the image |
| 8 | infinity |  |  | 57.74 | image |

Materials with two numbers are index / dispersion number. The index is for the D line. The second
number is not the usual Abbe number: it is (nD - 1) / (nG' - nD), where G' is the hydrogen line at
434.0 nm, one over the relative dispersion that the patent prints.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.51 | printed | text |

## Printed but not compared

- Other numbers and plots: see the source.

## Notes

- The lens data are from the [LensLibrary](https://github.com/nzhagen/LensLibrary) by Nathan Hagen
  (MIT license, Copyright (c) 2021 Nathan Hagen), files `zemax_files/895045a.zmx` and
  `prescription_files/0895045a.txt`. They were converted by a script.
- **Corrected** after the patent: the last lens is 1.8 thick, not 2.8. The Zemax report of the
  library has the values before the correction, so it is not used here.
- The radii are printed with one decimal only. A change of 0.05 in one of them moves the focal
  length by up to 1.5%, so the table can't give the printed 100 exactly. It gives 101.11.
- A second AI compared the numbers with the source and corrected: meaning of the second glass number
  (not an Abbe number for F and C).
- **Doubtful value** `f` (calculated 101.11): the reason is given in the notes above.
