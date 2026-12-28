# Telephoto lens, 10 elements, 295 mm, f/1.86

- lens: US4852984A/example-10
- source: US4852984A
- example: Example 10 in text.md
- type: telephoto lens
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 295
- f_number: 1.86
- half_field_deg: 4.2
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by Canon Kabushiki Kaisha from the patent "Telephoto lens of large aperture ratio".
It has 10 elements with spherical surfaces only. The focal length is 295 mm at f/1.86, with a half
field of 4.2 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 14, as in the Zemax file.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 4.2 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 182.888 | 30 | 1.43387 / 95.1 | element 1 |
| 2 | -475.747 | 1.08 | air |  |
| 3 | 123.033 | 19.8 | 1.43387 / 95.1 | element 2 |
| 4 | 350.757 | 10.2 | air |  |
| 5 | -744.375 | 7.05 | 1.65412 / 39.7 | element 3 |
| 6 | 239.522 | 22 | air |  |
| 7 | 98.022 | 23.33 | 1.497 / 81.6 | element 4 |
| 8 | 611.425 | 0.75 | air |  |
| 9 | 64.443 | 6.75 | 1.6968 / 55.5 | element 5 |
| 10 | 49.038 | 31.5 | air |  |
| 11 | 4164.527 | 9 | 1.84666 / 23.9 | element 6 |
| 12 | -184.043 | 3.75 | 1.6134 / 43.8 | element 7 |
| 13 | 73.948 | 54.3 | air |  |
| 14 | -47.659 | 6.6 | 1.65412 / 39.7 | element 8, stop |
| 15 | -223.545 | 12.74 | 1.618 / 63.4 | element 9 |
| 16 | -56.561 | 0.23 | air |  |
| 17 | 124.338 | 8.25 | 1.618 / 63.4 | element 10 |
| 18 | -388.653 | 90.8742 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 295 | mm | 1.18 | printed | the lens table of Example 10 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A program found the lens in the text of the patent with the help of the Zemax file
  `US04852984-2.ZMX` from the page [primes](https://www.lens-designs.com/photographic-primes) of
  lens-designs.com by Daniel J. Reiley, downloaded 2026-12-28. See NOTICE.md. All numbers in this
  file are the printed ones. The printed focal length follows from them.
- The patent also prints these spaces for other positions, mostly close focus. Only the first column
  is used here: d10 = 31.5, 52.43; d13 = 54.3, 33.37.
