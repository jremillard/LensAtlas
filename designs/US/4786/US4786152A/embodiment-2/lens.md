# Telephoto lens, 8 elements, 100 mm, f/2.8

- lens: US4786152A/embodiment-2
- source: US4786152A
- example: Embodiment 2 in text.md
- type: telephoto lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 2.8
- half_field_deg: 6
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by Minolta Camera Kabushiki Kaisha from the patent "Telephoto lens system". It has
8 elements with spherical surfaces only. The focal length is 100 mm at f/2.8, with a half field of 6
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 6.0 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 36.354 | 5.665 | 1.4931 / 83.55 | element 1 |
| 2 | -393.742 | 0.152 | air |  |
| 3 | 40.866 | 5.67 | 1.5168 / 64.2 | element 2 |
| 4 | 73.223 | 0.169 | air |  |
| 5 | 26.82 | 4.091 | 1.58913 / 61.11 | element 3 |
| 6 | 84.56 | 0.928 | air |  |
| 7 | 416.813 | 2.681 | 1.62588 / 35.7 | element 4 |
| 8 | 18.326 | 14.168 | air |  |
| 9 | 2276.659 | 2.108 | 1.75 / 25.14 | element 5 |
| 10 | -79.897 | 1.546 | 1.6405 / 60.08 | element 6 |
| 11 | 48.627 | 3.544 | air |  |
| 12 | 55.161 | 1.035 | 1.56732 / 42.84 | element 7 |
| 13 | 27.732 | 18.134 | air |  |
| 14 | 41.398 | 4.096 | 1.48749 / 70.44 | element 8 |
| 15 | -68.776 | 31.4853 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | the lens table of Embodiment 2 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A program found the lens in the text of the patent with the help of the Zemax file
  `US04786152-1.zmx` from the page [primes](https://www.lens-designs.com/photographic-primes) of
  lens-designs.com by Daniel J. Reiley, downloaded 2026-12-28. See NOTICE.md. All numbers in this
  file are the printed ones. The printed focal length follows from them.
- Stop: the drawing shows it just in front of surface 9, but the patent does not print its
  distance.
