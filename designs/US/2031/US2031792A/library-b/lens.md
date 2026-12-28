# Wide-angle lens, 4 elements, 75.7 mm

- lens: US2031792A/library-b
- source: US2031792A
- example: LensLibrary design 2031792b
- type: wide-angle lens
- elements: 4
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 75.7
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
| 1 | 12.63 | 4.89 | 1.6185 / 60.5 | 11.69 |  |
| 2 | 17.7 | 0.02 | air | 10.75 |  |
| 3 | 10.05 | 0.5 | 1.7261 / 29 | 8.489 |  |
| 4 | 8.29 | 7.69 | air | 7.478 |  |
| 5 | infinity | 7.69 | air | 2.322 | stop |
| 6 | -8.29 | 0.5 | 1.7261 / 29 | 7.433 |  |
| 7 | -10.05 | 0.02 | air | 8.424 |  |
| 8 | -18.95 | 5.07 | 1.6185 / 60.5 | 10.85 |  |
| 9 | -12.93 | 60.45531337 | air | 11.83 | to the image |
| 10 | infinity |  |  | 76.05 | image |

Materials with two numbers are index / Abbe number at the d line (587.6 nm).

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 75.7 | mm | 0.303 | printed | text |

## Printed but not compared

- Other numbers and plots: see the source.

## Notes

- The lens data are from the [LensLibrary](https://github.com/nzhagen/LensLibrary) by Nathan Hagen
  (MIT license, Copyright (c) 2021 Nathan Hagen), files `zemax_files/2031792b.zmx` and
  `prescription_files/2031792b.txt`. They were converted by a script.
- **Corrected** after the patent: the radii of the last lens are 18.95 and 12.93, not 17.70 and
  12.63. The Zemax report of the library has the values before the correction, so it is not used
  here.
- The patent has F/6.3 and 100 degrees; here it is F/12.5 and 90 degrees.
- A second AI compared the numbers with the source and corrected: meaning of the
  F-number, which is the image space F-number in the Zemax file and not the working F-number.
