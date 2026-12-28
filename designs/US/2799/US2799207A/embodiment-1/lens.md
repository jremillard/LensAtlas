# Camera lens, 5 elements, 1 mm, f/2.8

- lens: US2799207A/embodiment-1
- source: US2799207A
- example: Embodiment 1, page 3 of the PDF
- type: camera lens
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 2.8
- half_field_deg: 28
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens from the patent "Gauss type photographic objective containing two outer collective and
two inner dispersive members". It has 5 elements with spherical surfaces only. The focal length is 1
mm at f/2.8, with a half field of 28 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: in the space behind surface 4. The lens table prints only the whole space. The Zemax file has the
  stop 0.1249 behind surface 4.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 28 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 0.347219 | 0.07573 | 1.62041 / 60.3 | element 1 |
| 2 | 0.904131 | 0.00132 | air |  |
| 3 | 0.309462 | 0.06236 | 1.7552 / 27.5 | element 2 |
| 4 | 0.215955 | 0.24492 | air |  |
| 5 | -0.228743 | 0.01324 | 1.71736 / 29.5 | element 3 |
| 6 | 1.69089 | 0.09492 | 1.69067 / 54.9 | element 4 |
| 7 | -0.320794 | 0.00132 | air |  |
| 8 | -2.83857 | 0.0662 | 1.7552 / 27.5 | element 5 |
| 9 | -0.538549 | 0.7361 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | the lens table of Embodiment 1 |
| bf | paraxial focus from the last surface of the table |  | 0.7361 | mm | 0.006 | printed | the lens table of Embodiment 1 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- An AI read the table from the image of page 3 of the PDF, because the text of the patent office
  has reading errors there (see text.md). A program compared the numbers with the Zemax file
  `US02799207-1.zmx` from the page [primes](https://www.lens-designs.com/photographic-primes) of
  lens-designs.com by Daniel J. Reiley, downloaded 2026-12-28. See NOTICE.md. All numbers in this
  file are the printed ones. The printed focal length follows from them.
