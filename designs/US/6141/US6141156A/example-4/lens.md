# Zoom lens, 17 elements, 81.976 to 390 mm, f/4.6 to 5.7

- lens: US6141156A/example-4
- source: US6141156A
- example: Example 4 in text.md
- type: zoom lens
- elements: 17
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 81.976 to 390
- f_number: 4.6 to 5.7
- half_field_deg: 15.34 to 3.08
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Antivibration zoom lens". It has 17 elements with
spherical surfaces only. The focal length is 81.976 to 390 mm at f/4.6 to 5.7, with a half field of
15.34 to 3.08 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: behind surface 18, at the distance s18 in the table, from the Zemax file. The patent
  prints only the whole space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d13 | d18 | s18 | d20 | d25 | d28 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 81.976 | 4.6 | 15.335 | 3.28216 | 29.41049 | 4.99631 | 2.99631 | 36.32903 | 27.49313 | 40.9778 |
| 2 | 200 | 5.29 | 6.06 | 42.32542 | 16.32822 | 18.07858 | 16.07858 | 25.55992 | 18.06029 | 61.17974 |
| 3 | 390 | 5.701 | 3.075 | 60.55287 | 3.11555 | 31.29125 | 29.29125 | 29.88582 | 3.54032 | 71.37383 |

The spaces d change between the positions. Their numbers are those of the surface before them. s18 is
the part of d18 in front of the stop.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 126.4683 | 3.7 | 1.805182 / 25.41 | element 1 |
| 2 | 79.8195 | 11 | 1.49782 / 82.52 | element 2 |
| 3 | -919.6837 | 0.2 | air |  |
| 4 | 126.4244 | 7.1 | 1.48749 / 70.41 | element 3 |
| 5 | -801.5821 | d5 | air |  |
| 6 | -654.6276 | 3.8 | 1.805182 / 25.41 | element 4 |
| 7 | -57.1588 | 1.8 | 1.79631 / 40.9 | element 5 |
| 8 | 191.624 | 3.9836 | air |  |
| 9 | -89.7904 | 1.7 | 1.64 / 60.03 | element 6 |
| 10 | 33.2136 | 3.5 | 1.80384 / 33.89 | element 7 |
| 11 | 78.622 | 5.2156 | air |  |
| 12 | -118.7153 | 2 | 1.796681 / 45.37 | element 8 |
| 13 | 2148.6437 | d13 | air |  |
| 14 | 68.2852 | 4.2 | 1.48749 / 70.41 | element 9 |
| 15 | -176.2925 | 0.2 | air |  |
| 16 | 61.4056 | 5.2 | 1.49782 / 82.52 | element 10 |
| 17 | -90.2467 | 2 | 1.772789 / 49.45 | element 11 |
| 18 | -561.3466 | d18 | air |  |
| 19 | -62.6838 | 2.5 | 1.48749 / 70.41 | element 12 |
| 20 | -144.0193 | d20 | air |  |
| 21 | 147.6454 | 5.1 | 1.48749 / 70.41 | element 13 |
| 22 | -30.7496 | 1.5 | 1.805182 / 25.35 | element 14 |
| 23 | -53.5466 | 0.2 | air |  |
| 24 | 49.6104 | 2.9 | 1.48749 / 70.41 | element 15 |
| 25 | 418.8685 | d25 | air |  |
| 26 | -66.6285 | 1.4 | 1.796681 / 45.37 | element 16 |
| 27 | 25.4283 | 4 | 1.805182 / 25.35 | element 17 |
| 28 | 99.8403 | d28 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 81.976 | mm | 0.328 | printed | the lens table of Example 4 |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 40.9778 | mm | 0.164 | printed | the lens table of Example 4 |
| f_2 | focal length | position 2 | 200 | mm | 0.8 | printed | the lens table of Example 4 |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 61.17974 | mm | 0.245 | printed | the lens table of Example 4 |
| f_3 | focal length | position 3 | 390 | mm | 1.56 | printed | the lens table of Example 4 |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 71.37383 | mm | 0.285 | printed | the lens table of Example 4 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A program found the lens in the text of the patent with the help of the Zemax file
  `US006141156_Example04_Tale35.zmx` from the page
  [zooms](https://www.lens-designs.com/photographic-zooms) of lens-designs.com by Daniel J. Reiley,
  downloaded 2026-12-28. Prepared by Bill Claff (photonstophotos.net). See NOTICE.md. All numbers in
  this file are the printed ones. The printed focal length follows from them.
- The Zemax file differs from the patent: thickness of surface 8: 3.9836 here, 3.984 there;
  thickness of surface 11: 5.2156 here, 5.216 there.
- Field: the plots of the patent are labelled up to these angles.
- Aperture: the plots of the patent are labelled with these F-numbers.
