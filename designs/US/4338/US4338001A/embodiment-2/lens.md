# Telephoto lens, 5 elements, 100 mm, f/2.8

- lens: US4338001A/embodiment-2
- source: US4338001A
- example: Embodiment 2 in text.md
- type: telephoto lens
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 2.8
- half_field_deg: 6.8
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by Nippon Kogaku K.K. from the patent "Telephoto lens system". It has 5 elements
with spherical surfaces only. The focal length is 100 mm at f/2.8, with a half field of 6.8 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: in the space behind surface 6. The lens table prints only the whole space. The Zemax file has the
  stop 32.28 behind surface 6.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 6.8 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 55.012 | 6.389 | 1.50032 / 81.9 | element 1 |
| 2 | -78.244 | 1.167 | air |  |
| 3 | -76.698 | 2.056 | 1.7495 / 35 | element 2 |
| 4 | 207.222 | 3.5 | air |  |
| 5 | 43.208 | 5.111 | 1.65844 / 50.8 | element 3 |
| 6 | 133.333 | 50.5 | air |  |
| 7 | -19.722 | 1 | 1.51454 / 54.6 | element 4 |
| 8 | -305.556 | 0.278 | air |  |
| 9 | 122.222 | 2.778 | 1.79668 / 45.4 | element 5 |
| 10 | -90.107 | 22.9227 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | the lens table of Embodiment 2 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A program found the lens in the text of the patent with the help of the Zemax file
  `US004338001_Example02_Tale10.zmx` from the page [primes](https://www.lens-designs.com/photographic-primes) of
  lens-designs.com by Daniel J. Reiley, downloaded 2026-12-28. Prepared by Bill Claff
  (photonstophotos.net). See NOTICE.md. All numbers in this file are the printed ones. The printed
  focal length follows from them.
- The Zemax file is 1.8 times as large as the lens in the patent.
