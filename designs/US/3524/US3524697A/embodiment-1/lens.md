# Fisheye lens, 9 elements, 10 mm, f/5.6

- lens: US3524697A/embodiment-1
- source: US3524697A
- example: Embodiment 1, page 4 of the PDF
- type: fisheye lens
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 10
- f_number: 5.6
- half_field_deg: 110
- wavelength_um: 0.5876
- reading: AI

## Description

A fisheye lens from the patent "ACHROMATIC SUPER WIDE-ANGLE LENS". It has 9 elements with spherical
surfaces only. The focal length is 10 mm at f/5.6, with a half field of 110 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: in the space behind surface 9. The lens table prints only the whole space. The Zemax file has the
  stop 4 behind surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 110.0 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 88.722 | 4.5 | 1.61272 / 58.6 | element 1 |
| 2 | 30.356 | 24.5 | air |  |
| 3 | 89.627 | 3.9 | 1.62041 / 60.3 | element 2 |
| 4 | 14.301 | 15.5 | air |  |
| 5 | -66.282 | 1.3 | 1.48848 / 70.3 | element 3 |
| 6 | 17.127 | 5.8 | 1.7847 / 26 | element 4 |
| 7 | 59.586 | 3.2 | air |  |
| 8 | infinity | 1.9 | 1.51743 / 58.5 |  |
| 9 | infinity | 6.4 | air |  |
| 10 | -3220.849 | 5.6 | 1.78477 / 26 | element 5 |
| 11 | 14.816 | 11.3 | 1.74372 / 45 | element 6 |
| 12 | -56.365 | 0.2 | air |  |
| 13 | -305.981 | 4.8 | 1.76764 / 46.5 | element 7 |
| 14 | -28.988 | 17.2 | air |  |
| 15 | 64.417 | 2.6 | 1.78485 / 26 | element 8 |
| 16 | 22.224 | 17.4 | 1.6223 / 53.1 | element 9 |
| 17 | -69.508 | 17.8604 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 10 | mm | 0.051 | printed | the lens table of Embodiment 1 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- An AI read the table from the image of page 4 of the PDF, because the text of the patent office
  has reading errors there (see text.md). A program compared the numbers with the Zemax file
  `US003524697_Example01_Tale06.zmx` from the page
  [primes](https://www.lens-designs.com/photographic-primes) of lens-designs.com by Daniel J.
  Reiley, downloaded 2026-12-28. Prepared by Bill Claff (photonstophotos.net). See NOTICE.md. All
  numbers in this file are the printed ones. The printed focal length follows from them.
- The Zemax file differs from the patent: radius of surface 7: 59.586 here, 58.586 there.
