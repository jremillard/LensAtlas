# Camera lens, 10 elements, 100 mm, f/4

- lens: US4013349A/example-1
- source: US4013349A
- example: Example 1 in text.md
- type: camera lens
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 4
- half_field_deg: 40
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Wild Heerbrugg Aktiengesellschaft from the patent "Wide-angle objective". It has 10
elements with spherical surfaces only. The focal length is 100 mm at f/4, with a half field of 40
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: in the space behind surface 8. The lens table prints only the whole space. The Zemax file has the
  stop 2 behind surface 8.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 40 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 121.1 | 6.25 | 1.49782 / 67 | element 1 |
| 2 | 35.73 | 17.4 | air |  |
| 3 | 45.74 | 16.5 | 1.66892 / 45 | element 2 |
| 4 | -75.3 | 4.4 | 1.68064 / 37.2 | element 3 |
| 5 | 32 | 1.94 | air |  |
| 6 | 37 | 16.3 | 1.6583 / 57.3 | element 4 |
| 7 | -41.3 | 3.13 | 1.51454 / 64.3 | element 5 |
| 8 | infinity | 4.65 | air |  |
| 9 | -131.7 | 5 | 1.58913 / 61.3 | element 6 |
| 10 | 30.3 | 19.45 | 1.65113 / 55 | element 7 |
| 11 | -34.88 | 1.69 | air |  |
| 12 | -30.13 | 6.9 | 1.65317 / 39.6 | element 8 |
| 13 | 81.6 | 12.86 | 1.691 / 54.7 | element 9 |
| 14 | -45.44 | 16.31 | air |  |
| 15 | -33.97 | 2.8 | 1.6405 / 58 | element 10 |
| 16 | -82 | 57.348 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | the lens table of Example 1 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- An AI read the table in the text of the patent (see text.md). A program compared the numbers with
  the Zemax file `US04013349-1.zmx` from the page
  [primes](https://www.lens-designs.com/photographic-primes) of lens-designs.com by Daniel J.
  Reiley, downloaded 2026-12-28. See NOTICE.md. All numbers in this file are the printed ones. The
  printed focal length follows from them.
