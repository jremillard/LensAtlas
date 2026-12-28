# Telephoto lens, 14 elements, 200 mm, f/4

- lens: US5909319A/embodiment-3
- source: US5909319A
- example: Embodiment 3 in text.md
- type: telephoto lens
- elements: 14
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 200
- f_number: 4
- half_field_deg: 6.15
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by Nikon Corporation from the patent "Long focal length macrolens system". It has
14 elements with spherical surfaces only. The focal length is 200 mm at f/4, with a half field of
6.15 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: in the space behind surface 15. The lens table prints only the whole space. The Zemax file has the
  stop 2 behind surface 15.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 6.15 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 238.742 | 2.5 | 1.80454 / 39.6 | element 1 |
| 2 | 85.61 | 7 | 1.49782 / 82.6 | element 2 |
| 3 | -198 | 0.3 | air |  |
| 4 | 72.2 | 6 | 1.49782 / 82.6 | element 3 |
| 5 | 326.39 | 6.5 | air |  |
| 6 | 79 | 3.1 | 1.79631 / 40.9 | element 4 |
| 7 | 39.7 | 8.8 | 1.603 / 65.5 | element 5 |
| 8 | 5606.865 | 6.7335 | air |  |
| 9 | 252.272 | 2 | 1.62041 / 60.3 | element 6 |
| 10 | 31.635 | 5 | 1.80411 / 46.4 | element 7 |
| 11 | 65.971 | 3.802 | air |  |
| 12 | -126 | 1.5 | 1.80411 / 46.4 | element 8 |
| 13 | 166 | 4.4 | 1.79504 / 28.6 | element 9 |
| 14 | -66 | 1.7 | 1.64 / 60 | element 10 |
| 15 | 49.358 | 44.9932 | air |  |
| 16 | 1040.563 | 2 | 1.68893 / 31.2 | element 11 |
| 17 | 66.1 | 6 | 1.62041 / 60.3 | element 12 |
| 18 | -60.023 | 46.5 | air |  |
| 19 | -67.7 | 2.5 | 1.76684 / 46.8 | element 13 |
| 20 | 6038.104 | 0.4 | air |  |
| 21 | 114.6 | 5 | 1.54814 / 45.9 | element 14 |
| 22 | -143.936 | 57.3028 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 200 | mm | 0.8 | printed | the lens table of Embodiment 3 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A program found the lens in the text of the patent with the help of the Zemax file
  `US05909319-3.ZMX` from the page [primes](https://www.lens-designs.com/photographic-primes) of
  lens-designs.com by Daniel J. Reiley, downloaded 2026-12-28. See NOTICE.md. All numbers in this
  file are the printed ones. The printed focal length follows from them.
- The patent also prints these spaces for other positions, mostly close focus. Only the first column
  is used here: d8 = 6.7335, 16.0972, 39.0336; d11 = 3.802, 13.1656, 3.802; d15 = 44.9932, 26.2658,
  12.693.
