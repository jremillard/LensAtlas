# Camera lens, 4 elements, 100 mm, f/2.5

- lens: US3018688A/example-1
- source: US3018688A
- example: Example 1 (the only one), page 2 of the PDF
- type: camera lens
- elements: 4
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 2.5
- half_field_deg: 17.5
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens from the patent "Projection optical system". It has 4 elements with spherical surfaces
only. The focal length is 100 mm at f/2.5, with a half field of 17.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: -0.9437 behind surface 6, from the Zemax file. The patent prints only the whole space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 17.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 45.62 | 8.26 | 1.517 / 64.5 | element 1 |
| 2 | -272.37 | 0.47 | air |  |
| 3 | 29.86 | 7.32 | 1.541 / 59.9 | element 2 |
| 4 | 37.94 | 6.22 | air |  |
| 5 | -239.42 | 1.85 | 1.649 / 33.8 | element 3 |
| 6 | 26.74 | 26.96 | air |  |
| 7 | 97.08 | 6.69 | 1.541 / 59.9 | element 4 |
| 8 | -59.96 | 60.61 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | the lens table of Example 1 |
| bf | paraxial focus from the last surface of the table |  | 60.61 | mm | 0.242 | printed | the lens table of Example 1 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- An AI read the table from the image of page 2 of the PDF, because the text of the patent office
  has reading errors there (see text.md). A program compared the numbers with the Zemax file
  `US03018688-1.zmx` from the page [primes](https://www.lens-designs.com/photographic-primes) of
  lens-designs.com by Daniel J. Reiley, downloaded 2026-12-28. See NOTICE.md. All numbers in this
  file are the printed ones. The printed focal length follows from them.
- The Zemax file differs from the patent: thickness of surface 2: 0.047 here, 0.469995 there.
- The page prints .047 for the space behind surface 2. Its own formula (.004F to .005F) and the
  printed back focus 60.61 need 0.47, so 0.47 is used here.
- The distance is negative because the stop of the Zemax file is a plane 0.9437 in front of the
  vertex of surface 6. A real diaphragm stands in the air space.
