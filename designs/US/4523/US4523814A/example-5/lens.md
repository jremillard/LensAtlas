# Zoom lens, 18 elements, 28.82 to 132.448 mm

- lens: US4523814A/example-5
- source: US4523814A
- example: Example 5 in text.md
- type: zoom lens
- elements: 18
- surfaces: sphere
- materials: model glass
- configurations: 4
- object: infinity
- focal_length_mm: 28.82 to 132.448
- f_number: 4.1
- half_field_deg: 38.4 to 8.9
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Zoom lens". It has 18 elements
with spherical surfaces only. The focal length is 28.82 to 132.448 mm. The table gives 4 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: behind surface 14, at the distance s14 in the table, from the Zemax file. The patent
  prints only the whole space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d14 | s14 | d18 | d33 |
|---|---|---|---|---|---|---|---|---|
| 1 | 28.82 | 4.1 | 38.4 | 1.187 | 18.624 | 17.924 | 17.831 | 37.7453 |
| 2 | 50.02 | 4.1 | 23 | 13.367 | 11.032 | 10.332 | 9.59 | 52.1469 |
| 3 | 103.075 | 4.1 | 11.5 | 35.417 | 5.3 | 4.6 | 2.63 | 63.6905 |
| 4 | 132.448 | 4.1 | 8.9 | 44.753 | 3.207 | 2.507 | 0.781 | 59.9858 |

The spaces d change between the positions. Their numbers are those of the surface before them. s14 is
the part of d14 in front of the stop.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 377.37 | 2 | 1.80518 / 25.4 | element 1 |
| 2 | 69.147 | 1.2 | air |  |
| 3 | 70.16 | 9.77 | 1.72916 / 54.7 | element 2 |
| 4 | -533.185 | 0.15 | air |  |
| 5 | 69.12 | 5.39 | 1.883 / 40.8 | element 3 |
| 6 | 178.352 | d6 | air |  |
| 7 | 183.798 | 1.2 | 1.883 / 40.8 | element 4 |
| 8 | 18.372 | 5.7 | air |  |
| 9 | -116.421 | 1.3 | 1.83481 / 42.7 | element 5 |
| 10 | 57.6 | 0.1 | air |  |
| 11 | 27.915 | 1 | 1.8044 / 39.6 | element 6 |
| 12 | 21 | 6.61 | 1.7552 / 27.5 | element 7 |
| 13 | -29.21 | 1 | 1.81554 / 44.4 | element 8 |
| 14 | 76.7 | d14 | air |  |
| 15 | 26.946 | 2 | 1.7552 / 27.5 | element 9 |
| 16 | 22.606 | 2 | air |  |
| 17 | 33.306 | 3.3 | 1.7725 / 49.6 | element 10 |
| 18 | 173.952 | d18 | air |  |
| 19 | 31.8 | 4.5 | 1.618 / 63.4 | element 11 |
| 20 | -289.338 | 2.36 | air |  |
| 21 | -32 | 1.2 | 1.80518 / 25.4 | element 12 |
| 22 | -195 | 0.2 | air |  |
| 23 | 34.04 | 7.12 | 1.67 / 57.4 | element 13 |
| 24 | -30.134 | 2 | 1.56873 / 63.1 | element 14 |
| 25 | -96.9 | 0.3 | air |  |
| 26 | 165.1 | 1.3 | 1.883 / 40.8 | element 15 |
| 27 | 25.064 | 2.3 | air |  |
| 28 | 37.98 | 5.08 | 1.48749 / 70.1 | element 16 |
| 29 | -51.3 | 0.2 | air |  |
| 30 | 193.485 | 5.06 | 1.6668 / 33 | element 17 |
| 31 | -36.395 | 4.32 | air |  |
| 32 | -19.08 | 1.3 | 1.883 / 40.8 | element 18 |
| 33 | -56.405 | d33 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.82 | mm | 0.115 | printed | the lens table of Example 5 |
| f_2 | focal length | position 2 | 50.02 | mm | 0.2 | printed | the lens table of Example 5 |
| f_3 | focal length | position 3 | 103.075 | mm | 0.412 | printed | the lens table of Example 5 |
| f_4 | focal length | position 4 | 132.448 | mm | 0.53 | printed | the lens table of Example 5 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A program found the lens in the text of the patent with the help of the Zemax file
  `US004523814_Example05P.zmx` from the page
  [zooms](https://www.lens-designs.com/photographic-zooms) of lens-designs.com by Daniel J. Reiley,
  downloaded 2026-12-28. Prepared by Bill Claff (photonstophotos.net). See NOTICE.md. All numbers in
  this file are the printed ones. The printed focal length follows from them.
- Field: the plots of the patent are labelled up to these angles.
- Aperture: the plots of the patent are labelled with this F-number.
