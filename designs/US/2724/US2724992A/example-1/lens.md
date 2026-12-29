# Camera lens, 4 elements, 100 mm, f/2.8

- lens: US2724992A/example-1
- source: US2724992A
- example: Example 1, page 3 of the PDF
- type: camera lens
- elements: 4
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 2.8
- half_field_deg: 20
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens from the patent "Photographic objective comprising three axially aligned and air
spaced components". It has 4 elements with spherical surfaces only. The focal length is 100 mm at
f/2.8.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: 11.66 behind surface 2, from the Zemax file. The patent prints only the whole space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 20 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 37.3 | 7.5 | 1.6909 / 54.8 | element 1 |
| 2 | 305 | 8.6 | air |  |
| 3 | -83.8 | 1.6 | 1.64611 / 34 | element 2 |
| 4 | 33.5 | 8.9 | air |  |
| 5 | 316 | 1.4 | 1.60323 / 42.5 | element 3 |
| 6 | 37.2 | 10 | 1.717 / 47.9 | element 4 |
| 7 | -56.225 | 80.9011 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | the lens table of Example 1 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- An AI read the table from the image of page 3 of the PDF, because the text of the patent office
  has reading errors there (see text.md). A program compared the numbers with the Zemax file
  `US02724992-1.zmx` from the page [primes](https://www.lens-designs.com/photographic-primes) of
  lens-designs.com by Daniel J. Reiley, downloaded 2026-12-28. See NOTICE.md. All numbers in this
  file are the printed ones. The printed focal length follows from them.
- The Zemax file differs from the patent: index of surface 5: 1.60323 here, 1.63775 there.
- The distance is longer than the space because the stop of the Zemax file is a plane 3.06 behind
  the vertex of surface 3. A real diaphragm stands in the air space.
- Field: the plots of the patent are labelled up to this angle.
