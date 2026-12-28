# Fisheye lens, 10 elements, 1 mm, f/2.8

- lens: US3589798A/embodiment-2
- source: US3589798A
- example: Embodiment 2, page 6 of the PDF
- type: fisheye lens
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 2.8
- half_field_deg: 90
- wavelength_um: 0.5876
- reading: AI

## Description

A fisheye lens by Minolta Camera Kabushiki Kaisha from the patent "WIDE-ANGLE LENS SYSTEM WITH
CORRECTED LATERAL ABERRATION". It has 10 elements with spherical surfaces only. The focal length is
1 mm at f/2.8, with a half field of 90 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: in the space behind surface 11. The lens table prints only the whole space. The Zemax file has the
  stop 0.0981 behind surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 90.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 7.5832 | 0.13 | 1.6204 / 60.3 | element 1 |
| 2 | 1.187 | 0.4909 | air |  |
| 3 | 2.4787 | 0.12 | 1.6176 / 52.7 | element 2 |
| 4 | 1.0464 | 0.4784 | air |  |
| 5 | -2.7105 | 0.1 | 1.6205 / 60.3 | element 3 |
| 6 | 4.2057 | 0.4701 | 1.7495 / 34.9 | element 4 |
| 7 | -3.229 | 0.009 | air |  |
| 8 | 2.1747 | 0.4745 | 1.733 / 28.2 | element 5 |
| 9 | infinity | 0.1 | air |  |
| 10 | infinity | 0.0933 | 1.5994 / 40.8 |  |
| 11 | infinity | 0.2981 | air |  |
| 12 | -1.7075 | 0.3381 | 1.6214 / 61.2 | element 6 |
| 13 | -0.6079 | 0.1481 | 1.733 / 28.2 | element 7 |
| 14 | -1.3408 | 0.009 | air |  |
| 15 | -8.0756 | 0.085 | 1.74 / 37.5 | element 8 |
| 16 | 1.6141 | 0.395 | 1.5688 / 56 | element 9 |
| 17 | -2.045 | 0.009 | air |  |
| 18 | 3.3647 | 0.285 | 1.5168 / 64.2 | element 10 |
| 19 | -3.5348 | 2.27 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | the lens table of Embodiment 2 |
| bf | paraxial focus from the last surface of the table |  | 2.27 | mm | 0.00908 | printed | the lens table of Embodiment 2 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- An AI read the table from the image of page 6 of the PDF, because the text of the patent office
  has reading errors there (see text.md). A program compared the numbers with the Zemax file
  `US003589798_Example02P.zmx` from the page
  [primes](https://www.lens-designs.com/photographic-primes) of lens-designs.com by Daniel J.
  Reiley, downloaded 2026-12-28. Prepared by Bill Claff (photonstophotos.net). See NOTICE.md. All
  numbers in this file are the printed ones. The printed focal length follows from them.
- The Zemax file differs from the patent: thickness of surface 18: 0.285 here, 0.28 there.
