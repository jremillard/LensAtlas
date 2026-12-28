# Fisheye lens, 11 elements, 10 mm, f/5.6

- lens: US3524697A/embodiment-2
- source: US3524697A
- example: Embodiment 2, page 4 of the PDF
- type: fisheye lens
- elements: 11
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 10
- f_number: 5.6
- half_field_deg: 135
- wavelength_um: 0.5876
- reading: AI

## Description

A fisheye lens from the patent "ACHROMATIC SUPER WIDE-ANGLE LENS". It has 11 elements with spherical
surfaces only. The focal length is 10 mm at f/5.6, with a half field of 135 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: in the space behind surface 12. The lens table prints only the whole space. The Zemax file has the
  stop 4.1 behind surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 135.0 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 204.583 | 10.2 | 1.5168 / 64.2 | element 1 |
| 2 | 83.879 | 43 | air |  |
| 3 | 112.709 | 5.7 | 1.61272 / 58.6 | element 2 |
| 4 | 38.564 | 31.1 | air |  |
| 5 | 113.858 | 4.9 | 1.62041 / 60.3 | element 3 |
| 6 | 18.167 | 19.6 | air |  |
| 7 | -84.202 | 1.6 | 1.48848 / 70.3 | element 4 |
| 8 | 21.757 | 5.7 | 1.7847 / 26 | element 5 |
| 9 | -409.165 | 1.6 | 1.76764 / 46.5 | element 6 |
| 10 | 75.696 | 4.1 | air |  |
| 11 | infinity | 2.5 | 1.51743 / 58.5 |  |
| 12 | infinity | 8.2 | air |  |
| 13 | -4091.653 | 7.2 | 1.78477 / 26 | element 7 |
| 14 | 18.822 | 14.3 | 1.74443 / 49.4 | element 8 |
| 15 | -71.604 | 0.2 | air |  |
| 16 | -388.707 | 6.1 | 1.76764 / 46.5 | element 9 |
| 17 | -36.825 | 21.9 | air |  |
| 18 | 81.833 | 3.3 | 1.78485 / 26 | element 10 |
| 19 | 27.209 | 22.1 | 1.62041 / 60.3 | element 11 |
| 20 | -83.108 | 22.8594 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 10 | mm | 0.051 | printed | the lens table of Embodiment 2 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- An AI read the table from the image of page 4 of the PDF, because the text of the patent office
  has reading errors there (see text.md). A program compared the numbers with the Zemax file
  `US03524697-2.ZMX` from the page [primes](https://www.lens-designs.com/photographic-primes) of
  lens-designs.com by Daniel J. Reiley, downloaded 2026-12-28. See NOTICE.md. All numbers in this
  file are the printed ones. The printed focal length follows from them.
- The Zemax file differs from the patent: index of surface 5: 1.62041 here, 1.60311 there; index of
  surface 9: 1.76764 here, 1.7703 there; index of surface 16: 1.76764 here, 1.7703 there.
