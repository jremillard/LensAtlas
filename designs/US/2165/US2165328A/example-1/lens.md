# Camera lens, 4 elements, 100 mm, f/3.5

- lens: US2165328A/example-1
- source: US2165328A
- example: Example 1, page 2 of the PDF
- type: camera lens
- elements: 4
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 3.5
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens from the patent "Lens". It has 4 elements with spherical surfaces only. The focal
length is 100 mm at f/3.5.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: 7.063 behind surface 4, from the Zemax file. The patent prints only the whole space.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 30 | 5 | 1.62 / 60.4 | element 1 |
| 2 | 386 | 5.52 | air |  |
| 3 | -77.7 | 3.72 | 1.575 / 41.4 | element 2 |
| 4 | 25.9 | 6.88 | air |  |
| 5 | 81.2 | 7.99 | 1.637 / 56.1 | element 3 |
| 6 | -20.9 | 2 | 1.523 / 50.5 | element 4 |
| 7 | -113.7 | 81.2438 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | the lens table of Example 1 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- An AI read the table from the image of page 2 of the PDF, because the text of the patent office
  has reading errors there (see text.md). A program compared the numbers with the Zemax file
  `US02165328-1.ZMX` from the page [primes](https://www.lens-designs.com/photographic-primes) of
  lens-designs.com by Daniel J. Reiley, downloaded 2026-12-28. See NOTICE.md. All numbers in this
  file are the printed ones. The printed focal length follows from them.
- The Zemax file differs from the patent: thickness of surface 2: 5.52 here, 5.40983 there; index of
  surface 3: 1.575 here, 1.58144 there.
- The distance is longer than the space because the stop of the Zemax file is a plane 0.183 behind
  the vertex of surface 5. A real diaphragm stands in the air space.
