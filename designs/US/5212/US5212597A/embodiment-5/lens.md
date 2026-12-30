# Projection lens for a television tube, 141.1 mm, F/1.1

- lens: US5212597A/embodiment-5
- source: US5212597A
- example: embodiment 5, in text.md
- type: projection lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 141.1
- f_number: 1.1
- wavelength_um: 0.5461
- reading: AI

## Description

A lens for a video projector with cathode ray tubes, by Fuji. It throws the picture of a bright
one-color tube on a large screen, more than 22 times larger. Four aspheric plastic lenses do the
correcting, glass lenses with a cemented pair do the work. Two plates with cooling liquid between
them stand in front of the tube. The table runs from the screen to the tube.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the e line (546.1 nm), see the notes. The Abbe number is as printed.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 3347.4 from surface 1.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 233.78 | 12 | 1.49217 / 57.2 | asphere |
| 2 | infinity | 33.49 | air | asphere |
| 3 | -112.78 | 10 | 1.49217 / 57.2 | asphere |
| 4 | -105.35 | 17.15 | air | asphere |
| 5 | -147.65 | 4.5 | 1.59155 / 36.8 |  |
| 6 | 139.78 | 1.36 | air |  |
| 7 | 138.64 | 26.95 | 1.73890 / 54.2 |  |
| 8 | -295.78 | 6.66 | air |  |
| 9 | 102.65 | 38.8 | 1.60586 / 63.0 |  |
| 10 | -162.52 | 4.75 | 1.85160 / 30.2 |  |
| 11 | -405.54 | 32.51 | air |  |
| 12 | -403.43 | 9 | 1.49217 / 57.2 | asphere |
| 13 | -282.91 | 37.24 | air | asphere |
| 14 | -60.3 | 4.9 | 1.49217 / 57.2 | asphere |
| 15 | -1941.46 | 5.4 | air | asphere |
| 16 | infinity | 6.5 | 1.54212 | glass plate |
| 17 | infinity | 4.81 | 1.43000 | cooling liquid |
| 18 | infinity | 5.75 | 1.57125 | front plate of the tube |
| 19 | infinity | 0 | air |  |

Materials are index / Abbe number; a number alone is the index.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | -1.315002E-07 | -8.3303212E-12 | -6.2695348E-16 | -1.7725284E-19 |
| 2 | 0 | 2.1684066E-08 | 4.0831475E-12 | -7.1172807E-16 | -1.0935648E-19 |
| 3 | 0 | 6.3715896E-07 | -7.7727237E-11 | 6.3176244E-15 | -1.9108412E-19 |
| 4 | 0 | 4.6533706E-07 | -7.5139162E-11 | 6.7069834E-15 | -2.425135E-19 |
| 12 | 0 | -7.8200334E-07 | 3.1862923E-11 | -8.6099283E-16 | -1.1342997E-21 |
| 13 | 0 | -4.3268398E-07 | -1.2927298E-11 | 3.5458889E-14 | -1.1489533E-17 |
| 14 | 0 | 1.901696E-07 | -1.6952749E-10 | 9.3618812E-14 | -1.9716303E-17 |
| 15 | 0 | -1.2723903E-07 | -3.7573942E-11 | 4.6667094E-15 | 3.8043569E-19 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 141.1 | mm | 0.85 | printed | embodiment 5 |
| magnification | magnification, image on the tube | object at the distance above | -0.044425 |  | 0.0002 | printed | embodiment 5, printed as 22.51 towards the screen |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Object: the distance of the screen is not printed. It is calculated from the printed
  magnification.
- The table was read by an AI from the text of the patent and traced before it was taken.
- Index: The text says that the refractive index is at the e line.
