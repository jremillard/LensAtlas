# Camera lens, 10 elements, 392.007 mm, f/2.88

- lens: US5438455A/embodiment-1
- source: US5438455A
- example: Embodiment 1 in text.md
- type: camera lens
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 392.007
- f_number: 2.88
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Nikon Corporation from the patent "Internal focus telephoto lens for an auto focus
camera". It has 10 elements with spherical surfaces only. The focal length is 392.007 mm at f/2.88.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: in the space behind surface 11. The lens table prints only the whole space. The Zemax file has the
  stop 10.36 behind surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 198.753 | 19.7 | 1.49782 / 82.6 | element 1 |
| 2 | -543.38 | 0.1 | air |  |
| 3 | 165.419 | 16.7 | 1.49782 / 82.6 | element 2 |
| 4 | -2363.7 | 3.3 | air |  |
| 5 | -810.41 | 6.5 | 1.7495 / 35.2 | element 3 |
| 6 | 369.129 | 71.3 | air |  |
| 7 | 155.231 | 4.5 | 1.6968 / 55.6 | element 4 |
| 8 | 61.012 | 17.5 | 1.59319 / 67.9 | element 5 |
| 9 | 286.104 | 8.2485 | air |  |
| 10 | -308.425 | 4.5 | 1.5168 / 64.1 | element 6 |
| 11 | 121.973 | 19.8 | air |  |
| 12 | -283.082 | 7 | 1.84666 / 23.8 | element 7 |
| 13 | -84.3 | 4 | 1.53172 / 49.1 | element 8 |
| 14 | 97.213 | 23.0326 | air |  |
| 15 | 138.856 | 10.2 | 1.49782 / 82.6 | element 9 |
| 16 | -80.085 | 5 | 1.68893 / 31.1 | element 10 |
| 17 | -130.842 | 46.34 | air |  |
| 18 | infinity | 2 | 1.5168 / 64.1 |  |
| 19 | infinity | 104.5069 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 392.0066 | mm | 1.57 | printed | the lens table of Embodiment 1 |
| bf | paraxial focus from the last surface of the table |  | 104.5069 | mm | 0.418 | printed | the lens table of Embodiment 1 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A program found the lens in the text of the patent with the help of the Zemax file
  `US05438455-1.zmx` from the page [primes](https://www.lens-designs.com/photographic-primes) of
  lens-designs.com by Daniel J. Reiley, downloaded 2026-12-28. See NOTICE.md. All numbers in this
  file are the printed ones. The printed focal length follows from them.
- The patent also prints these spaces for other positions, mostly close focus. Only the first column
  is used here: d9 = 8.2485, 26.0802; d14 = 23.0326, 5.2009.
