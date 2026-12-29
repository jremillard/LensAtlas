# Camera lens, 5 elements, 1 mm, f/6.3

- lens: US2417736A/example-1
- source: US2417736A
- example: Example 1, page 2 of the PDF
- type: camera lens
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 6.3
- half_field_deg: 16
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens from the patent "Optical objective". It has 5 elements with spherical surfaces only.
The focal length is 1 mm at f/6.3, with a half field of 16 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: 0.03909 behind surface 5, from the Zemax file. The patent prints only the whole space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 16 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 0.3339 | 0.0421 | 1.613 / 57.6 | element 1 |
| 2 | -0.3131 | 0.018 | 1.53 / 51.9 | element 2 |
| 3 | 1.848 | 0.0601 | air |  |
| 4 | -0.3316 | 0.018 | 1.547 / 45.7 | element 3 |
| 5 | 0.3131 | 0.0651 | air |  |
| 6 | infinity | 0.015 | 1.547 / 45.7 | element 4 |
| 7 | 0.2672 | 0.0301 | 1.613 / 57.6 | element 5 |
| 8 | -0.3181 | 0.897 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | the lens table of Example 1 |
| bf | paraxial focus from the last surface of the table |  | 0.897 | mm | 0.006 | printed | the lens table of Example 1 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- An AI read the table from the image of page 2 of the PDF, because the text of the patent office
  has reading errors there (see text.md). A program compared the numbers with the Zemax file
  `US02417736-1.zmx` from the page [primes](https://www.lens-designs.com/photographic-primes) of
  lens-designs.com by Daniel J. Reiley, downloaded 2026-12-28. See NOTICE.md. All numbers in this
  file are the printed ones. The printed focal length follows from them.
- The Zemax file differs from the patent: thickness of surface 3: 0.0601 here, 0.0610006 there;
  thickness of surface 5: 0.0651 here, 0.0751008 there.
- The space around the stop is a little different in the Zemax file. The stop is put at the same
  fraction of the printed space.
