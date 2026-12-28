# Fisheye lens, 12 elements, 6.3 mm, f/2.8

- lens: US3737214A/example-1
- source: US3737214A
- example: Example 1, page 7 of the PDF
- type: fisheye lens
- elements: 12
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.3
- f_number: 2.8
- half_field_deg: 110
- wavelength_um: 0.5876
- reading: AI

## Description

A fisheye lens by Nippon Kogaku K.K. from the patent "WIDE ANGLE FISHEYE LENS". It has 12 elements
with spherical surfaces only. The focal length is 6.3 mm at f/2.8, with a half field of 110 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: in the space behind surface 17. The lens table prints only the whole space. The Zemax file has the
  stop 4.6 behind surface 17.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 110.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 143.47 | 7 | 1.5168 / 64.2 | element 1 |
| 2 | 52.5 | 28 | air |  |
| 3 | 76.4 | 3.8 | 1.5168 / 64.2 | element 2 |
| 4 | 31.521 | 21.8 | air |  |
| 5 | 150 | 3 | 1.5168 / 64.2 | element 3 |
| 6 | 17.1 | 16.5 | air |  |
| 7 | -60 | 7 | 1.62041 / 60.3 | element 4 |
| 8 | 22.625 | 0.6 | air |  |
| 9 | 23.9 | 12.6 | 1.72825 / 28.3 | element 5 |
| 10 | 78.988 | 25 | air |  |
| 11 | infinity | 1.8 | 1.51823 / 59 |  |
| 12 | infinity | 2.8 | air |  |
| 13 | 278.333 | 3 | 1.64831 / 33.8 | element 6 |
| 14 | -185.42 | 0.1 | air |  |
| 15 | 52.03 | 7 | 1.53375 / 55.4 | element 7 |
| 16 | -28.5 | 2 | 1.7725 / 49.5 | element 8 |
| 17 | -77 | 13 | air |  |
| 18 | 45 | 8 | 1.51823 / 59 | element 9 |
| 19 | -14.4 | 0.6 | 1.79631 / 40.8 | element 10 |
| 20 | -34.5 | 0.1 | air |  |
| 21 | -110 | 1 | 1.71736 / 29.5 | element 11 |
| 22 | 35 | 3.5 | 1.5168 / 64.2 | element 12 |
| 23 | -25.763 | 37.657 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.3 | mm | 0.051 | printed | the lens table of Example 1 |
| bf | paraxial focus from the last surface of the table |  | 37.657 | mm | 0.151 | printed | the lens table of Example 1 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- An AI read the table from the image of page 7 of the PDF, because the text of the patent office
  has reading errors there (see text.md). A program compared the numbers with the Zemax file
  `US003737214_Example01P.zmx` from the page
  [primes](https://www.lens-designs.com/photographic-primes) of lens-designs.com by Daniel J.
  Reiley, downloaded 2026-12-28. Prepared by Bill Claff (photonstophotos.net). See NOTICE.md. All
  numbers in this file are the printed ones. The printed focal length follows from them.
- The Zemax file differs from the patent: thickness of surface 3: 3.8 here, 3 there.
- The text prints the radius of surface 18 with the other sign. With the sign used here, which is
  that of the Zemax file, the printed focal length follows.
- The patent prints no Abbe number for the filter at surface 11. It has the same index as the glass
  with 59.0, so 59.0 is used.
