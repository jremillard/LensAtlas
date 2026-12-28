# Camera lens, 4 elements, 100 mm, f/12.5

- lens: US895045A/library-b
- source: US895045A
- example: LensLibrary design 895045b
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
| 1 | 16.3 | 2.8 | 1.6042 / 33.56 | 6.196 |  |
| 2 | 6.5 | 1.86 | 1.5639 / 40.49 | 4.474 |  |
| 3 | 17.2 | 1.4 | air | 4.178 |  |
| 4 | infinity | 1.4 | air | 3.58 | stop |
| 5 | -18.6 | 1.4 | 1.5101 / 46.3 | 4.22 |  |
| 6 | 24.2 | 1.86 | 1.6211 / 47.85 | 5.522 |  |
| 7 | -20.4 | 93.52433473 | air | 5.703 | to the image |
| 8 | infinity |  |  | 57.96 | image |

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
  (MIT license, Copyright (c) 2021 Nathan Hagen), files `zemax_files/895045b.zmx` and
  `prescription_files/0895045b.txt`. They were converted by a script.
- **Corrected** after the patent: the index of the second lens is 1.5639, not 1.5939. The Zemax
  report of the library has the values before the correction, so it is not used here.
- A second AI compared the numbers with the source and corrected: meaning of the second glass number
  (not an Abbe number for F and C).
