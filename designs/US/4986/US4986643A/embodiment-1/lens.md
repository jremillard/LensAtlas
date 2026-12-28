# Telephoto lens, 9 elements, 105 mm, f/2.86

- lens: US4986643A/embodiment-1
- source: US4986643A
- example: Embodiment 1 in text.md
- type: telephoto lens
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 105
- f_number: 2.86
- half_field_deg: 11.55
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by Nikon Corporation from the patent "Lens system capable of close-up
photographing". It has 9 elements with spherical surfaces only. The focal length is 105 mm at
f/2.86, with a half field of 11.55 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: in the space behind surface 6. The lens table prints only the whole space. The Zemax file has the
  stop 21.92 behind surface 6.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 11.55 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 89.135 | 4.3 | 1.6968 / 55.6 | element 1 |
| 2 | -825.458 | 0.2 | air |  |
| 3 | 34.325 | 6 | 1.6968 / 55.6 | element 2 |
| 4 | 84.778 | 2 | air |  |
| 5 | 177.749 | 2 | 1.62588 / 35.7 | element 3 |
| 6 | 26.811 | 29.603 | air |  |
| 7 | -30.223 | 2 | 1.64831 / 33.7 | element 4 |
| 8 | -2217.934 | 7.5 | 1.6935 / 53.7 | element 5 |
| 9 | -38.62 | 0.2 | air |  |
| 10 | 637.422 | 4.3 | 1.72 / 50.2 | element 6 |
| 11 | -68.917 | 3.331 | air |  |
| 12 | -91.534 | 3.5 | 1.80458 / 25.5 | element 7 |
| 13 | -57.798 | 13.03 | air |  |
| 14 | -43.991 | 2 | 1.79631 / 40.9 | element 8 |
| 15 | 79.429 | 1.5 | air |  |
| 16 | 80.085 | 4.5 | 1.74443 / 49.5 | element 9 |
| 17 | -111.511 | 42.154 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 105 | mm | 0.42 | printed | the lens table of Embodiment 1 |
| bf | paraxial focus from the last surface of the table |  | 42.154 | mm | 0.169 | printed | the lens table of Embodiment 1 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A program found the lens in the text of the patent with the help of the Zemax file
  `US04986643-1.zmx` from the page [primes](https://www.lens-designs.com/photographic-primes) of
  lens-designs.com by Daniel J. Reiley, downloaded 2026-12-28. See NOTICE.md. All numbers in this
  file are the printed ones. The printed focal length follows from them.
- The text of the patent gives the stop as 5.2 in front of surface 7, that is 24.403 behind surface
  6 at infinity. Use that place.
- The patent also prints these spaces for other positions, mostly close focus. Only the first column
  is used here: d6 = 29.603, 27.918, 26.262; d11 = 3.331, 37.033, 70.146.
