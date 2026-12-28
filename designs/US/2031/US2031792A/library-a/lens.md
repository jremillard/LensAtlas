# Wide-angle lens, 4 elements, 66 mm

- lens: US2031792A/library-a
- source: US2031792A
- example: LensLibrary design 2031792a
- type: wide-angle lens
- elements: 4
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 66
- half_field_deg: 45
- wavelength_um: 0.4861327, 0.5875618, 0.6562725
- reading: LensLibrary

## Description

A symmetric wide-angle lens by Robert Richter of Zeiss, the Topogon type, with strongly curved
menisci, from the patent "Anastigmatic objective for photography and projection".

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z.
- Semi-diameters are those of the Zemax file. They only limit rays where the remarks say so.

## System

- Object at infinity.
- Stop: surface 5.
- F-number 12.5 (focal length divided by entrance pupil diameter).
- Fields, field angle in deg, in y: 0, 30, 45.
- Wavelengths: 0.4861327, 0.5875618, 0.6562725 um. The main one is 0.5875618 um.
- Rays are aimed at the stop, so its paraxial size is filled for every field.
- Image: surface 10, plane.

## Prescription

| surface | radius | thickness | material | semi-diameter | remarks |
|---|---|---|---|---|---|
| 1 | 11.25 | 4.44 | 1.6201 / 60.4 | 10.39 |  |
| 2 | 16.55 | 0.02 | air | 9.604 |  |
| 3 | 9.094 | 0.5 | 1.7172 / 29.5 | 7.511 |  |
| 4 | 7.35 | 6.49 | air | 6.536 |  |
| 5 | infinity | 6.49 | air | 1.997 | stop |
| 6 | -7.35 | 0.5 | 1.7172 / 29.5 | 6.491 |  |
| 7 | -9.094 | 0.02 | air | 7.445 |  |
| 8 | -16.55 | 4.44 | 1.6201 / 60.4 | 9.456 |  |
| 9 | -11.25 | 51.94152138 | air | 10.32 | to the image |
| 10 | infinity |  |  | 67.46 | image |

Materials with two numbers are index / Abbe number at the d line (587.6 nm).

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 66.0 | mm | 0.264 | printed | text |

## Printed but not compared

- Other numbers and plots: see the source.

## Notes

- The lens data are from the [LensLibrary](https://github.com/nzhagen/LensLibrary) by Nathan Hagen
  (MIT license, Copyright (c) 2021 Nathan Hagen), files `zemax_files/2031792a.zmx` and
  `prescription_files/2031792a.txt`. They were converted by a script.
- **Corrected** after the patent: the central air gap is 12.98, not 13.98. The Zemax report of the
  library has the values before the correction, so it is not used here.
- The patent has F/6.3 and 100 degrees; here it is F/12.5 and 90 degrees.
- A second AI compared the numbers with the source and corrected: meaning of the
  F-number, which is the image space F-number in the Zemax file and not the working F-number;
  tolerance of the focal length (0.264 instead of 0.51), because the patent prints 66.0.
