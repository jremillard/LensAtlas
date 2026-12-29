# Zoom lens, 17 elements, 37.74 mm, f/5.2

- lens: US7227698B2/example-1
- source: US7227698B2
- example: Example 1 in text.md
- type: zoom lens
- elements: 17
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 37.74
- f_number: 5.2
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Konica Minolta Photo Imaging, Inc. from the patent "Optical unit, and image taking
apparatus provided therewith". It has 17 elements and 4 aspheric surfaces. The focal length is 37.74
mm at f/5.2.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 15, as in the Zemax file.
- Entrance pupil diameter: focal length divided by F-number.
- Field: image heights up to 4.5.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 43.419 | 0.8 | 1.92286 / 20.88 | element 1 |
| 2 | 19.667 | 2.15 | air |  |
| 3 | infinity | 12.349 | 1.883 / 40.79 |  |
| 4 | infinity | 0.1 | air |  |
| 5 | 30.532 | 2.016 | 1.58913 / 61.25 | element 2 |
| 6 | -40.926 | 0.1 | air |  |
| 7 | 16.808 | 1.757 | 1.497 / 81.61 | element 3 |
| 8 | 99.776 | 9.81 | air |  |
| 9 | -124.542 | 0.8 | 1.7725 / 49.77 | element 4 |
| 10 | 7.058 | 2.378 | air | asphere |
| 11 | -9.524 | 1.038 | 1.72916 / 54.67 | element 5 |
| 12 | 12.65 | 0.01 | 1.514 / 42.83 | element 6 |
| 13 | 12.65 | 1.476 | 1.92286 / 20.88 | element 7 |
| 14 | -48.404 | 0.984 | air |  |
| 15 | infinity | 0.5 | air | stop |
| 16 | 11.975 | 4.379 | 1.6935 / 53.39 | element 8, asphere |
| 17 | -10.341 | 0.01 | 1.514 / 42.83 | element 9 |
| 18 | -10.341 | 0.7 | 1.80518 / 25.46 | element 10 |
| 19 | -43.772 | 9.841 | air |  |
| 20 | 18.39 | 0.7 | 1.883 / 40.79 | element 11 |
| 21 | 10.262 | 0.01 | 1.514 / 42.83 | element 12 |
| 22 | 10.262 | 2.935 | 1.58144 / 40.89 | element 13 |
| 23 | -23.748 | 0.903 | air |  |
| 24 | -9.495 | 1.271 | 1.8061 / 33.27 | element 14 |
| 25 | -55.61 | 0.432 | air |  |
| 26 | 26.936 | 2.227 | 1.497 / 81.61 | element 15 |
| 27 | -19.736 | 29.913 | air |  |
| 28 | 19.346 | 4 | 1.53048 / 55.72 | element 16, asphere |
| 29 | -16.159 | 0.27 | air | asphere |
| 30 | -200 | 0.893 | 1.84666 / 23.78 | element 17 |
| 31 | 18.29 | 6 | air |  |
| 32 | infinity | 0.5 | 1.5168 / 64.2 |  |
| 33 | infinity | 1.0002 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 10 | 0 | -1.0197203E-04 | -5.9864948E-06 | 6.3239314E-07 | -2.2955553E-08 |
| 16 | 0 | -9.0047005E-05 | 1.0298751E-06 | -6.7772055E-08 | 2.0176346E-09 |
| 28 | 0 | -1.5307901E-05 | -1.6093656E-05 | 5.0352433E-07 | -1.1138404E-08 |
| 29 | 0 | 1.9494141E-04 | -1.2810081E-05 | 1.8629352E-07 | -3.8610777E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 37.74 | mm | 0.151 | printed | the lens table of Example 1 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A program found the lens in the text of the patent with the help of the Zemax file
  `US07227698-1.ZMX` from the page [zooms](https://www.lens-designs.com/photographic-zooms) of
  lens-designs.com by Daniel J. Reiley, downloaded 2026-12-28. See NOTICE.md. All numbers in this
  file are the printed ones. The printed focal length follows from them.
- The Zemax file differs from the patent: radius of surface 31: 18.29 here, 19.29 there.
- This is a zoom lens. Only one position is given here, that of the Zemax file; the patent prints
  the spaces of the others.
- Field: the plots of the patent are labelled up to this height.
