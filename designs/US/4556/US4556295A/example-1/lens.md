# Telephoto lens, 10 elements, 195 mm, f/4.1

- lens: US4556295A/example-1
- source: US4556295A
- example: Example 1 in text.md
- type: telephoto lens
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 195
- f_number: 4.1
- half_field_deg: 6.2
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Ultracompact telephoto
lens". It has 10 elements with spherical surfaces only. The focal length is 195 mm at f/4.1, with a
half field of 6.2 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 11, as in the Zemax file.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 6.2 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 44.184 | 8.578 | 1.618 / 63.4 | element 1 |
| 2 | 639.967 | 0.2 | air |  |
| 3 | 39.074 | 9.039 | 1.43387 / 95.2 | element 2 |
| 4 | -476.693 | 1.313 | air |  |
| 5 | -256.327 | 3.19 | 1.834 / 37.2 | element 3 |
| 6 | 35.458 | 0.15 | air |  |
| 7 | 23.142 | 8.41 | 1.43387 / 95.2 | element 4 |
| 8 | 131.889 | 13.474 | air |  |
| 9 | -235.363 | 1.7 | 1.804 / 46.6 | element 5 |
| 10 | 13.838 | 5.876 | 1.6398 / 34.5 | element 6 |
| 11 | -39.056 | 1.876 | air | stop |
| 12 | -30.538 | 1.38 | 1.804 / 46.6 | element 7 |
| 13 | 26.996 | 4.514 | 1.5927 / 35.3 | element 8 |
| 14 | -21.918 | 1.883 | air |  |
| 15 | -16.202 | 1.36 | 1.804 / 46.6 | element 9 |
| 16 | -96.073 | 10.558 | air |  |
| 17 | 52.324 | 3.433 | 1.48749 / 70.1 | element 10 |
| 18 | -1000 | 40.113 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 195 | mm | 0.78 | printed | the lens table of Example 1 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A program found the lens in the text of the patent with the help of the Zemax file
  `US04556295-1.zmx` from the page [primes](https://www.lens-designs.com/photographic-primes) of
  lens-designs.com by Daniel J. Reiley, downloaded 2026-12-28. See NOTICE.md. All numbers in this
  file are the printed ones. The printed focal length follows from them.
