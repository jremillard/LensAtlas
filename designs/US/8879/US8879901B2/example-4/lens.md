# Camera lens, 4 elements, 90.6 mm, f/0.9

- lens: US8879901B2/example-4
- source: US8879901B2
- example: Example 4 in text.md
- type: camera lens
- elements: 4
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 90.6
- f_number: 0.9
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Caldwell Photographic, Inc. from the patent "Optical attachment for reducing the
focal length of an objective lens". It has 4 elements with spherical surfaces only. The focal length
is 90.6 mm at f/0.9.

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
| 1 | -157.246 | 1.3 | 1.48749 / 70.236252 | element 1 |
| 2 | 740.474 | 0.25 | air |  |
| 3 | 19.918 | 5.605 | 1.804 / 46.570373 | element 2 |
| 4 | 36.489 | 0.574 | air |  |
| 5 | 45.975 | 1 | 1.717362 / 29.518091 | element 3 |
| 6 | 16.396 | 2.951 | air |  |
| 7 | 36.004 | 3.227 | 1.729157 / 54.680013 | element 4 |
| 8 | infinity | 8 | air |  |
| 9 | infinity | 4 | 1.517417 / 52.430903 |  |
| 10 | infinity | 67.3812 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 90.6 | mm | 0.362 | printed | the lens table of Example 4 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A program found the lens in the text of the patent with the help of the Zemax file
  `US008879901_Example04P.zmx` from the page
  [primes](https://www.lens-designs.com/photographic-primes) of lens-designs.com by Daniel J.
  Reiley, downloaded 2026-12-28. Prepared by Bill Claff (photonstophotos.net). See NOTICE.md. All
  numbers in this file are the printed ones. The printed focal length follows from them.
- The patent gives the glasses only by name or code: surface 1 S-FSL5, surface 3 S-LAH65, surface 5
  S-TIH1, surface 7 S-LAL18, surface 9 S-NSL36. The indices and Abbe numbers of named glasses are
  those of the maker's catalog at the d line, from the glass files of ZemaxGlass, not from the
  patent.
- The Zemax file differs from the patent: radius of surface 7: 36.004 here, 33.861 there.
