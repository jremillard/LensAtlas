# Telephoto lens, 7 elements, 135 mm, f/2

- lens: US4447137A/example-1
- source: US4447137A
- example: Example 1 in text.md
- type: telephoto lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 135
- f_number: 2
- half_field_deg: 9
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Large-aperture telephoto
lens". It has 7 elements with spherical surfaces only. The focal length is 135 mm at f/2, with a
half field of 9 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: in the space behind surface 7. The lens table prints only the whole space. The Zemax file has the
  stop 22.44 behind surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 9.0 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 64.573 | 11.45 | 1.618 / 63.4 | element 1 |
| 2 | 3710.762 | 0.1 | air |  |
| 3 | 50.679 | 4.05 | 1.7495 / 35.3 | element 2 |
| 4 | 38.886 | 10.07 | 1.72916 / 54.7 | element 3 |
| 5 | 94.734 | 3.68 | air |  |
| 6 | 383.622 | 10.16 | 1.68893 / 31.1 | element 4 |
| 7 | 29.564 | 26.73 | air |  |
| 8 | -41.519 | 3.55 | 1.80518 / 25.4 | element 5 |
| 9 | -41.5 | 16.7 | air |  |
| 10 | 70.634 | 4.05 | 1.7 / 48.1 | element 6 |
| 11 | 119.936 | 4.05 | air |  |
| 12 | 250.369 | 3.54 | 1.7 / 48.1 | element 7 |
| 13 | 1996.195 | 40.9839 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 135 | mm | 0.54 | printed | the lens table of Example 1 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A program found the lens in the text of the patent with the help of the Zemax file
  `US04447137-1.zmx` from the page [primes](https://www.lens-designs.com/photographic-primes) of lens-designs.com
  by Daniel J. Reiley, downloaded 2026-12-28. See NOTICE.md. All numbers in this file are the
  printed ones. The printed focal length follows from them.
