# Telephoto lens, 8 elements, 1 mm, f/3.5

- lens: US2862418A/example-1
- source: US2862418A
- example: Example 1, page 3 of the PDF
- type: telephoto lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 3.5
- half_field_deg: 10
- wavelength_um: 0.5876
- reading: AI

## Description

A telephoto lens from the patent "Inverted telephoto objective". It has 8 elements with spherical
surfaces only. The focal length is 1 mm at f/3.5, with a half field of 10 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: 1.067 behind surface 4, from the Zemax file. The patent prints only the whole space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 10.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.2071 | 0.1717 | 1.72 / 29.2 | element 1 |
| 2 | -6.2025 | 0.0145 | air |  |
| 3 | infinity | 0.1048 | 1.5838 / 46 | element 2 |
| 4 | 0.4104 | 0.9371 | air |  |
| 5 | -2.1771 | 0.0566 | 1.7 / 30.1 | element 3 |
| 6 | 0.9303 | 0.2053 | 1.7 / 47.8 | element 4 |
| 7 | -0.8306 | 1.0399 | air |  |
| 8 | 3.9984 | 0.1234 | 1.617 / 55 | element 5 |
| 9 | -1.1306 | 0.0747 | 1.72 / 29.2 | element 6 |
| 10 | -2.2932 | 0.0073 | air |  |
| 11 | 1.5435 | 0.1234 | 1.617 / 55 | element 7 |
| 12 | -4.77 | 0.0747 | 1.72 / 29.2 | element 8 |
| 13 | 3.5972 | 1.027 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | the lens table of Example 1 |
| bf | paraxial focus from the last surface of the table |  | 1.027 | mm | 0.006 | printed | the lens table of Example 1 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- An AI read the table from the image of page 3 of the PDF, because the text of the patent office
  has reading errors there (see text.md). A program compared the numbers with the Zemax file
  `US02862418-1.zmx` from the page [primes](https://www.lens-designs.com/photographic-primes) of
  lens-designs.com by Daniel J. Reiley, downloaded 2026-12-28. See NOTICE.md. All numbers in this
  file are the printed ones. The printed focal length follows from them.
- The Zemax file differs from the patent: index of surface 6: 1.7 here, 1.7 there; index of surface
  5: 1.7 here, 1.7 there.
- The patent claims a reversed telephoto lens (negative front member).
- The distance is longer than the space because the stop of the Zemax file is a plane 0.13 behind
  the vertex of surface 5. A real diaphragm stands in the air space.
