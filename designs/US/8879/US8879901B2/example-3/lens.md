# Camera lens, 4 elements, 84.6 mm, f/0.9

- lens: US8879901B2/example-3
- source: US8879901B2
- example: Example 3 in text.md
- type: camera lens
- elements: 4
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 84.6
- f_number: 0.9
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Caldwell Photographic, Inc. from the patent "Optical attachment for reducing the
focal length of an objective lens". It has 4 elements with spherical surfaces only. The focal length
is 84.6 mm at f/0.9.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -286.097 | 1.2 | 1.517417 / 52.430903 | element 1 |
| 2 | 82.858 | 0.25 | air |  |
| 3 | 24.687 | 7.3 | 1.834807 / 42.713673 | element 2 |
| 4 | 144.812 | 1.307 | air |  |
| 5 | 538.031 | 1 | 1.717362 / 29.518091 | element 3 |
| 6 | 19.712 | 2.855 | air |  |
| 7 | 33.861 | 4.681 | 1.772499 / 49.598371 | element 4 |
| 8 | -631.959 | 8.93 | air |  |
| 9 | infinity | 2 | 1.517417 / 52.430903 |  |
| 10 | infinity | 62.4358 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 84.6 | mm | 0.338 | printed | the lens table of Example 3 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A program found the lens in the text of the patent with the help of the Zemax file
  `US008879901_Example03P.zmx` from the page
  [primes](https://www.lens-designs.com/photographic-primes) of lens-designs.com by Daniel J.
  Reiley, downloaded 2026-12-28. Prepared by Bill Claff (photonstophotos.net). See NOTICE.md. All
  numbers in this file are the printed ones. The printed focal length follows from them.
- The patent gives the glasses only by name or code: surface 1 S-NSL36, surface 3 S-LAH55, surface 5
  S-TIH1, surface 7 S-LAH66, surface 9 S-NSL36. The indices and Abbe numbers of named glasses are
  those of the maker's catalog at the d line, from the glass files of ZemaxGlass, not from the
  patent.
