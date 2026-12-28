# Telephoto lens, 5 elements, 1 mm, f/4

- lens: US3502394A/table-1
- source: US3502394A
- example: Table 1, page 3 of the PDF
- type: telephoto lens
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 4
- half_field_deg: 4.5
- wavelength_um: 0.5876
- reading: AI

## Description

A telephoto lens from the patent "LENS SYSTEM OF LARGE TELEPHOTO RATIO". It has 5 elements with
spherical surfaces only. The focal length is 1 mm at f/4, with a half field of 4.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: in the space behind surface 6. The lens table prints only the whole space. The Zemax file has the
  stop 0.2733 behind surface 6.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 4.5 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 0.4025 | 0.044 | 1.50977 / 61.9 | element 1 |
| 2 | -2.8201 | 0.0535 | air |  |
| 3 | -0.74505 | 0.01 | 1.71736 / 29.5 | element 2 |
| 4 | 1.6033 | 0.001 | air |  |
| 5 | 0.28222 | 0.035 | 1.48749 / 70 | element 3 |
| 6 | 3.4511 | 0.37 | air |  |
| 7 | -0.1255 | 0.005 | 1.72916 / 54.8 | element 4 |
| 8 | 0.70126 | 0.00876 | air |  |
| 9 | 0.408 | 0.01 | 1.762 / 40.3 | element 5 |
| 10 | -0.29247 | 0.2495 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | the lens table of Table 1 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- An AI read the table from the image of page 3 of the PDF, because the text of the patent office
  has reading errors there (see text.md). A program compared the numbers with the Zemax file
  `US003502394_Example01P.zmx` from the page
  [primes](https://www.lens-designs.com/photographic-primes) of lens-designs.com by Daniel J.
  Reiley, downloaded 2026-12-28. Prepared by Bill Claff (photonstophotos.net). See NOTICE.md. All
  numbers in this file are the printed ones. The printed focal length follows from them.
