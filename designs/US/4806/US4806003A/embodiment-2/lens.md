# Camera lens, 10 elements, 100 mm, f/1.45

- lens: US4806003A/embodiment-2
- source: US4806003A
- example: Embodiment 2 in text.md
- type: camera lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 1.45
- half_field_deg: 32
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Minolta Camera Kabushiki Kaisha from the patent "Inverted-telephoto type wide angle
lens system". It has 10 elements and one aspheric surface. The focal length is 100 mm at f/1.45,
with a half field of 32 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: in the space behind surface 11. The lens table prints only the whole space. The Zemax file has the
  stop 11.68 behind surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 32.0 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 239.866 | 5.364 | 1.6228 / 56.98 | element 1 |
| 2 | 81.017 | 28.732 | air |  |
| 3 | -286.259 | 5.634 | 1.6172 / 54 | element 2 |
| 4 | 155.205 | 9.859 | air |  |
| 5 | 155.466 | 18.31 | 1.7885 / 45.68 | element 3 |
| 6 | -380.593 | 22.535 | air |  |
| 7 | 177.527 | 16.62 | 1.7885 / 45.68 | element 4 |
| 8 | -966.828 | 0.563 | air |  |
| 9 | 114.698 | 28.169 | 1.765 / 46.25 | element 5 |
| 10 | -90.911 | 5.635 | 1.72342 / 37.88 | element 6 |
| 11 | 83.782 | 33.803 | air |  |
| 12 | -57.194 | 5.634 | 1.7552 / 27.51 | element 7 |
| 13 | 238.447 | 18.31 | 1.72 / 50.31 | element 8 |
| 14 | -97.321 | 0.563 | air |  |
| 15 | -246.649 | 9.859 | 1.72 / 50.31 | element 9 |
| 16 | -159.563 | 0.563 | air | asphere |
| 17 | 1154.173 | 19.155 | 1.72 / 50.31 | element 10 |
| 18 | -97.584 | 104.9734 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 16 | 0 | 2.9251E-07 | 3.6733E-11 | -4.6789E-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | the lens table of Embodiment 2 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A program found the lens in the text of the patent with the help of the Zemax file
  `US004806003_Example02P.zmx` from the page
  [primes](https://www.lens-designs.com/photographic-primes) of lens-designs.com by Daniel J.
  Reiley, downloaded 2026-12-28. Prepared by Bill Claff (photonstophotos.net). See NOTICE.md. All
  numbers in this file are the printed ones. The printed focal length follows from them.
- The Zemax file differs from the patent: thickness of surface 1: 5.364 here, 5.36286 there;
  thickness of surface 4: 9.859 here, 9.86001 there; thickness of surface 5: 18.31 here, 18.3115
  there; thickness of surface 10: 5.635 here, 5.63429 there; thickness of surface 13: 18.31 here,
  18.3115 there; thickness of surface 15: 9.859 here, 9.86001 there.
- The Zemax file is 0.35 times as large as the lens in the patent.
