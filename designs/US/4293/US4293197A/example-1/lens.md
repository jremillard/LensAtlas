# Telephoto lens, 8 elements, 100 mm, f/4

- lens: US4293197A/example-1
- source: US4293197A
- example: Example 1 in text.md
- type: telephoto lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 4
- half_field_deg: 4.5
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Telephoto lens with small
telephoto ratio". It has 8 elements with spherical surfaces only. The focal length is 100 mm at f/4,
with a half field of 4.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: in the space behind surface 8. The lens table prints only the whole space. The Zemax file has the
  stop 13.96 behind surface 8.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 4.5 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 28.45 | 3.79 | 1.497 / 81.3 | element 1 |
| 2 | -373.8 | 0.03 | air |  |
| 3 | 27.31 | 3.08 | 1.497 / 81.3 | element 2 |
| 4 | 162.76 | 1.88 | air |  |
| 5 | -335.17 | 1.64 | 1.8061 / 40.9 | element 3 |
| 6 | 27.03 | 0.03 | air |  |
| 7 | 14.07 | 3.79 | 1.497 / 81.3 | element 4 |
| 8 | 46.93 | 14.96 | air |  |
| 9 | -13.97 | 1.11 | 1.79952 / 42.2 | element 5 |
| 10 | 7.12 | 0 | air |  |
| 11 | 7.12 | 1.81 | 1.5927 / 35.3 | element 6 |
| 12 | -29.56 | 11.71 | air |  |
| 13 | -15.42 | 0.76 | 1.883 / 40.8 | element 7 |
| 14 | -178.5 | 0.64 | air |  |
| 15 | 59.84 | 1.87 | 1.69895 / 30.1 | element 8 |
| 16 | -16.86 | 13.271 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | the lens table of Example 1 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A program found the lens in the text of the patent with the help of the Zemax file
  `US004293197_Example01P.zmx` from the page [primes](https://www.lens-designs.com/photographic-primes) of
  lens-designs.com by Daniel J. Reiley, downloaded 2026-12-28. Prepared by Bill Claff
  (photonstophotos.net). See NOTICE.md. All numbers in this file are the printed ones. The printed
  focal length follows from them.
- The Zemax file is 2.7199 times as large as the lens in the patent.
