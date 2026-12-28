# Camera lens, 4 elements, 1 mm, f/2.8

- lens: US2854889A/example-1
- source: US2854889A
- example: Example 1, page 3 of the PDF
- type: camera lens
- elements: 4
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 2.8
- half_field_deg: 22.5
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens from the patent "Three-membered photographic objective". It has 4 elements with
spherical surfaces only. The focal length is 1 mm at f/2.8, with a half field of 22.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: in the space behind surface 3. The lens table prints only the whole space. The Zemax file has the
  stop 0.05675 behind surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 22.5 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 0.42971 | 0.098 | 1.691 / 54.8 | element 1 |
| 2 | -1.15325 | 0.021 | 1.54869 / 45.4 | element 2 |
| 3 | 3.06847 | 0.08161 | air |  |
| 4 | -0.59064 | 0.01872 | 1.6398 / 34.6 | element 3 |
| 5 | 0.40928 | 0.1064 | air |  |
| 6 | 1.83931 | 0.07046 | 1.691 / 54.8 | element 4 |
| 7 | -0.48906 | 0.7981 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | the lens table of Example 1 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- An AI read the table from the image of page 3 of the PDF, because the text of the patent office
  has reading errors there (see text.md). A program compared the numbers with the Zemax file
  `US02854889-1.zmx` from the page [primes](https://www.lens-designs.com/photographic-primes) of
  lens-designs.com by Daniel J. Reiley, downloaded 2026-12-28. See NOTICE.md. All numbers in this
  file are the printed ones. The printed focal length follows from them.
