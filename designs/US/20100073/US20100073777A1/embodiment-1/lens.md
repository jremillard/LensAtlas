# Camera lens, 9 elements, 56.36 mm, f/1.4

- lens: US20100073777A1/embodiment-1
- source: US20100073777A1
- example: Embodiment 1 in text.md
- type: camera lens
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 56.36
- f_number: 1.4
- half_field_deg: 14.3
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by HOYA CORPORATION from the patent "PHOTOGRAPHIC LENS SYSTEM AND ELECTRONIC IMAGING
DEVICE USING THE SAME". It has 9 elements with spherical surfaces only. The focal length is 56.36 mm
at f/1.4, with a half field of 14.3 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: 7.49 behind surface 6, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 14.3 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 50.922 | 5.5 | 1.7725 / 49.6 | element 1 |
| 2 | 328.301 | 0.1 | air |  |
| 3 | 29.259 | 5.16 | 1.8061 / 40.9 | element 2 |
| 4 | 50.46 | 2.66 | air |  |
| 5 | 63.688 | 1.41 | 1.69895 / 30.1 | element 3 |
| 6 | 19.203 | 9.68 | air |  |
| 7 | -150 | 2 | 1.58144 / 40.7 | element 4 |
| 8 | infinity | 5.49 | air |  |
| 9 | -19.31 | 1.5 | 1.76182 / 26.5 | element 5 |
| 10 | 77.297 | 9.43 | 1.834 / 37.2 | element 6 |
| 11 | -28.608 | 0.1 | air |  |
| 12 | -251.725 | 3.24 | 1.8061 / 40.9 | element 7 |
| 13 | -64 | 0.1 | air |  |
| 14 | 104 | 3.42 | 1.5924 / 68.3 | element 8 |
| 15 | -197.685 | 1 | air |  |
| 16 | infinity | 3 | 1.48749 / 70.2 | element 9 |
| 17 | -174.75 | 38.7303 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 56.36 | mm | 0.225 | printed | the lens table of Embodiment 1 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- An AI read the table in the text of the patent (see text.md). A program compared the numbers with
  the Zemax file `US20100073777_Example01P.zmx` from the page
  [primes](https://www.lens-designs.com/photographic-primes) of lens-designs.com by Daniel J.
  Reiley, downloaded 2026-12-28. Prepared by Bill Claff (photonstophotos.net). See NOTICE.md. All
  numbers in this file are the printed ones. The printed focal length follows from them.
- The patent also has a cover glass 2.00 thick, 37.41 behind surface 17, without its index. It is
  left out here, so the image is at the paraxial focus of the lens alone.
