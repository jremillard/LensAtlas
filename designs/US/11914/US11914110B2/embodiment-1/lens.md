# Miniature camera lens, 6 elements, 5.5 mm, f/1.69

- lens: US11914110B2/embodiment-1
- source: US11914110B2
- example: Embodiment 1, in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.5
- f_number: 1.69
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by ZHEJIANG SUNNY OPTICS CO., LTD. from the patent "Photographic optical
system". It has 6 elements and 12 aspheric surfaces. The focal length is 5.5 mm at f/1.69.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Field: image heights up to 4.75.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.711 | air | stop |
| 2 | 2.1851 | 0.9771 | 1.55 / 56.1 | 1 in the patent, element 1, asphere |
| 3 | 8.7953 | 0.1428 | air | 2 in the patent, asphere |
| 4 | 7.1197 | 0.2456 | 1.67 / 20.4 | 3 in the patent, element 2, asphere |
| 5 | 3.9573 | 0.3956 | air | 4 in the patent, asphere |
| 6 | 18.0808 | 0.5604 | 1.54 / 55.7 | 5 in the patent, element 3, asphere |
| 7 | -88.8219 | 0.2018 | air | 6 in the patent, asphere |
| 8 | -17.0729 | 0.6028 | 1.67 / 20.4 | 7 in the patent, element 4, asphere |
| 9 | -48.1719 | 0.4634 | air | 8 in the patent, asphere |
| 10 | 256.4264 | 0.8946 | 1.55 / 56.1 | 9 in the patent, element 5, asphere |
| 11 | -1.7337 | 0.3933 | air | 10 in the patent, asphere |
| 12 | -3.1363 | 0.5475 | 1.54 / 55.7 | 11 in the patent, element 6, asphere |
| 13 | 2.3584 | 0.274 | air | 12 in the patent, asphere |
| 14 | infinity | 0.21 | 1.52 / 64.2 | 13 in the patent |
| 15 | infinity | 0.7912 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 2 | 0.0027 | -0.0014304 | 0.0086937 | -0.017385 | 0.022318 | -0.018171 | 0.0093766 | -0.0029888 | 0.00053601 | -4.2198e-05 |
| 3 | -73.051 | -0.019305 | 0.018495 | -0.012501 | 0.013562 | -0.017028 | 0.013575 | -0.0062576 | 0.001541 | -0.00015763 |
| 4 | -29.699 | -0.064995 | 0.061193 | -0.024692 | 0.018002 | -0.03117 | 0.032239 | -0.017531 | 0.004906 | -0.0005595 |
| 5 | -2.6251 | -0.046805 | 0.060452 | -0.055829 | 0.11431 | -0.18116 | 0.17141 | -0.093332 | 0.027227 | -0.003265 |
| 6 | -99 | -0.035567 | 0.019088 | -0.046905 | 0.064179 | -0.062094 | 0.0383 | -0.014397 | 0.0028259 | -0.00019255 |
| 7 | 99 | -0.060548 | 0.02249 | -0.055819 | 0.081464 | -0.087056 | 0.060591 | -0.025833 | 0.0061451 | -0.00062619 |
| 8 | 99 | -0.073371 | 0.021583 | -0.038994 | 0.055579 | -0.057388 | 0.038509 | -0.015642 | 0.0035511 | -0.00034823 |
| 9 | 99 | -0.058456 | 0.029089 | -0.037065 | 0.036498 | -0.023374 | 0.0096348 | -0.0024647 | 0.00035555 | -2.1927e-05 |
| 10 | 99 | -0.025423 | 7.7336e-05 | 0.00066994 | -0.0021733 | 0.00108 | -9.5867e-05 | -6.6958e-05 | 1.9214e-05 | -1.4822e-06 |
| 11 | -5.0926 | -0.036454 | 0.01353 | -0.0034348 | -0.0010883 | 0.00092497 | -0.00020948 | 1.9551e-05 | -5.4985e-07 | -1.1891e-08 |
| 12 | -3.6149 | -0.051822 | 0.024423 | -0.012209 | 0.0042176 | -0.0008421 | 9.9621e-05 | -6.9863e-06 | 2.7029e-07 | -4.4678e-09 |
| 13 | -13.0482 | -0.032057 | 0.011499 | -0.003569 | 0.00078497 | -0.00011952 | 1.2161e-05 | -7.8491e-07 | 2.8887e-08 | -4.58e-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.5 | mm | 0.088 | printed | lens table of Embodiment 1 in text.md |
| f_element1 | focal length of element 1 in air |  | 5.06 | mm | 0.0405 | printed | lens table of Embodiment 1 in text.md |
| f_element2 | focal length of element 2 in air |  | -13.79 | mm | 0.11 | printed | lens table of Embodiment 1 in text.md |
| f_element3 | focal length of element 3 in air |  | 28.04 | mm | 0.224 | printed | lens table of Embodiment 1 in text.md |
| f_element4 | focal length of element 4 in air |  | -39.96 | mm | 0.32 | printed | lens table of Embodiment 1 in text.md |
| f_element5 | focal length of element 5 in air |  | 3.16 | mm | 0.0253 | printed | lens table of Embodiment 1 in text.md |
| f_element6 | focal length of element 6 in air |  | -2.42 | mm | 0.0194 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The stop is a row of its own in front of the lens in the patent, 0.711 behind the vertex of the
  first lens surface. It is surface 1 here, so every lens surface has a number that is higher by one
  than in the patent.
- Focal length: the table gives 5.423 mm and the patent prints 5.50. The indices are printed with
  two decimals only, which explains the difference: with indices inside this rounding, the same for
  all lenses of this maker in the collection part, every printed focal length follows within about
  0.2 %.
