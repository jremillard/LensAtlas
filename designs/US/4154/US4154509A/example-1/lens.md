# Camera lens, 5 elements, 100 mm, f/2.8

- lens: US4154509A/example-1
- source: US4154509A
- example: Example 1 in text.md
- type: camera lens
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 2.8
- half_field_deg: 28
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Miniaturized semi-wide-angle
photographic lens". It has 5 elements with spherical surfaces only. The focal length is 100 mm at
f/2.8, with a half field of 28 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: in the space behind surface 4. The lens table prints only the whole space. The Zemax file has the
  stop 3.215 behind surface 4.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 28.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 76.57 | 10.16 | 1.883 / 41 | element 1 |
| 2 | -303.4 | 6.74 | air |  |
| 3 | -53.82 | 4.09 | 1.68893 / 31.1 | element 2 |
| 4 | 88.06 | 6.43 | air |  |
| 5 | -64.45 | 2.41 | 1.69895 / 30.1 | element 3 |
| 6 | 425.49 | 7.22 | 1.816 / 46.8 | element 4 |
| 7 | -50.69 | 0.24 | air |  |
| 8 | -212.57 | 4.33 | 1.804 / 46.6 | element 5 |
| 9 | -68.86 | 91.9 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | the lens table of Example 1 |
| bf | paraxial focus from the last surface of the table |  | 91.9 | mm | 0.368 | printed | the lens table of Example 1 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A program found the lens in the text of the patent with the help of the Zemax file
  `US004154509_Example01P.zmx` from the page
  [primes](https://www.lens-designs.com/photographic-primes) of lens-designs.com by Daniel J.
  Reiley, downloaded 2026-12-28. Prepared by Bill Claff (photonstophotos.net). See NOTICE.md. All
  numbers in this file are the printed ones. The printed focal length follows from them.
- The Zemax file is 0.4 times as large as the lens in the patent.
