# Zoom lens, 15 elements, 36 to 68.5 mm, f/2.85 to 2.86

- lens: US6320698B1/embodiment-3
- source: US6320698B1
- example: Embodiment 3 in text.md
- type: zoom lens
- elements: 15
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 36 to 68.5
- f_number: 2.85 to 2.86
- half_field_deg: 31.75 to 17.1
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens with vibration reduction function". It
has 15 elements with spherical surfaces only. The focal length is 36 to 68.5 mm at f/2.85 to 2.86,
with a half field of 31.75 to 17.1 degrees. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: behind surface 16, at the distance s16 in the table, from the Zemax file. The patent
  prints only the whole space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d8 | d16 | s16 | d21 | d27 |
|---|---|---|---|---|---|---|---|---|
| 1 | 36 | 2.85 | 31.75 | 35.90188 | 5.57243 | 3.57243 | 17.7571 | 37.8905 |
| 2 | 68.5 | 2.86 | 17.1 | 2.80378 | 16.43503 | 14.43503 | 6.7945 | 48.7527 |

The spaces d change between the positions. Their numbers are those of the surface before them. s16 is
the part of d16 in front of the stop.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 149.4295 | 3 | 1.80458 / 25.5 | element 1 |
| 2 | 398.3922 | 0.2 | air |  |
| 3 | 214.5071 | 2.1 | 1.67025 / 57.53 | element 2 |
| 4 | 39.0567 | 7.7 | air |  |
| 5 | -720.3689 | 2 | 1.67025 / 57.53 | element 3 |
| 6 | 42.9937 | 3.1 | air |  |
| 7 | 42.4532 | 3.5 | 1.86074 / 23.01 | element 4 |
| 8 | 65.3028 | d8 | air |  |
| 9 | 44.0854 | 1.4 | 1.86074 / 23.01 | element 5 |
| 10 | 27.129 | 9 | 1.48749 / 70.41 | element 6 |
| 11 | -70.466 | 1.4 | 1.80458 / 25.5 | element 7 |
| 12 | -113.6333 | 0.1 | air |  |
| 13 | 56.671 | 5.8 | 1.48749 / 70.41 | element 8 |
| 14 | -77.8313 | 0.1 | air |  |
| 15 | 34.8137 | 3.6 | 1.51835 / 60.23 | element 9 |
| 16 | 71.4894 | d16 | air |  |
| 17 | -60.8388 | 2.4 | 1.86074 / 23.01 | element 10 |
| 18 | -32.421 | 1.1 | 1.5186 / 69.98 | element 11 |
| 19 | 680.4752 | 1.3 | air |  |
| 20 | -111.6932 | 1.4 | 1.5186 / 69.98 | element 12 |
| 21 | 40.4027 | d21 | air |  |
| 22 | -64.1884 | 5 | 1.58913 / 61.09 | element 13 |
| 23 | -29.0449 | 0.1 | air |  |
| 24 | 56.9417 | 5 | 1.62041 / 60.14 | element 14 |
| 25 | -64.3742 | 2.3 | air |  |
| 26 | -32.8044 | 1.4 | 1.80458 / 25.5 | element 15 |
| 27 | -142.6489 | d27 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36 | mm | 0.144 | printed | the lens table of Embodiment 3 |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 37.8905 | mm | 0.152 | printed | the lens table of Embodiment 3 |
| f_2 | focal length | position 2 | 68.5 | mm | 0.274 | printed | the lens table of Embodiment 3 |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 48.7527 | mm | 0.195 | printed | the lens table of Embodiment 3 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A program found the lens in the text of the patent with the help of the Zemax file
  `US006320698_Example03P.zmx` from the page
  [zooms](https://www.lens-designs.com/photographic-zooms) of lens-designs.com by Daniel J. Reiley,
  downloaded 2026-12-28. Prepared by Bill Claff (photonstophotos.net). See NOTICE.md. All numbers in
  this file are the printed ones. The printed focal length follows from them.
