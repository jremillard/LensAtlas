# Telephoto lens, 15 elements, 589.1 mm, f/4.1

- lens: US6115188A/example-15
- source: US6115188A
- example: Example 15 in text.md
- type: telephoto lens
- elements: 15
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 589.1
- f_number: 4.1
- half_field_deg: 2.1
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by Canon Kabushiki Kaisha from the patent "Optical system and optical apparatus
having the same". It has 15 elements with spherical surfaces only. The focal length is 589.1 mm at
f/4.1, with a half field of 2.1 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 14, as in the Zemax file.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 2.1 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 248.202 | 20 | 1.496999 / 81.6 | element 1 |
| 2 | -498.43 | 41.18 | air |  |
| 3 | 167.006 | 13.8 | 1.496999 / 81.6 | element 2 |
| 4 | -9370.595 | 3.95 | air |  |
| 5 | -423.56 | 6 | 1.834807 / 42.7 | element 3 |
| 6 | 267.381 | 55.58 | air |  |
| 7 | 143.102 | 16 | 1.43387 / 95.1 | element 4 |
| 8 | -431.781 | 19.02 | air |  |
| 9 | 61.131 | 8 | 1.51633 / 64.2 | element 5 |
| 10 | 51.651 | 24.07 | air |  |
| 11 | 444.828 | 5 | 1.805181 / 25.4 | element 6 |
| 12 | -175.088 | 3 | 1.834807 / 42.7 | element 7 |
| 13 | 109.777 | 78.36 | air |  |
| 14 | infinity | 3 | air | stop |
| 15 | 110.947 | 2 | 1.805177 / 25.4 | element 8 |
| 16 | 43.577 | 7 | 1.638539 / 55.4 | element 9 |
| 17 | -252.266 | 1.5 | air |  |
| 18 | 99.592 | 4.5 | 1.805181 / 25.4 | element 10 |
| 19 | -196.139 | 2 | 1.58913 / 61.2 | element 11 |
| 20 | 42.436 | 5.64 | air |  |
| 21 | -97.387 | 2 | 1.772499 / 49.6 | element 12 |
| 22 | 91.771 | 3.5 | air |  |
| 23 | 99.542 | 8 | 1.647689 / 33.8 | element 13 |
| 24 | -56.012 | 2 | 1.805177 / 25.4 | element 14 |
| 25 | -669.242 | 5 | air |  |
| 26 | 99.606 | 5 | 1.581439 / 40.8 | element 15 |
| 27 | -224.105 | 30 | air |  |
| 28 | infinity | 20 | air |  |
| 29 | infinity | 2 | 1.51633 / 64.2 |  |
| 30 | infinity | 68.3244 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 589.1 | mm | 2.36 | printed | the lens table of Example 15 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A program found the lens in the text of the patent with the help of the Zemax file
  `US06115188-15.zmx` from the page [primes](https://www.lens-designs.com/photographic-primes) of
  lens-designs.com by Daniel J. Reiley, downloaded 2026-12-28. See NOTICE.md. All numbers in this
  file are the printed ones. The printed focal length follows from them.
