# Macro lens down to life size, 45.3 mm

- lens: US7009779B2/embodiment
- source: US7009779B2
- example: Tables I and II, in text.md
- type: macro lens
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: finite
- focal_length_mm: 45.3
- wavelength_um: 0.5876
- reading: AI

## Description

A macro lens by Tamron. It focuses from far away to life size. The front group moves out, and the
space to the weak negative rear group grows, so the picture stays good at every distance.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 9.
- Aperture: not given in the text. No expected value depends on it.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

| position | object distance | d14 | d18 |
|---|---|---|---|
| 1 | infinity | 0.8959 | 42.203 |
| 2 | 56.9 | 18.906 | 60.213 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 31.6199 | 1.5 | 1.6968/55.5 |  |
| 2 | 16.7527 | 5.5085 | air |  |
| 3 | 35.0056 | 3 | 1.71736/29.5 |  |
| 4 | 112.245 | 1 | air |  |
| 5 | 21.0899 | 3.8 | 1.72/50.2 |  |
| 6 | -113.6018 | 1 | air |  |
| 7 | -236.0144 | 1.5 | 1.62004/36.3 |  |
| 8 | 16.2037 | 4 | air |  |
| 9 | infinity | 4 | air | stop |
| 10 | -18.5743 | 2 | 1.71736/29.5 |  |
| 11 | 43.759 | 5 | 1.72/50.2 |  |
| 12 | -19.9225 | 0.2 | air |  |
| 13 | 77.1221 | 3.5 | 1.7725/49.6 |  |
| 14 | -69.501 | d14 | air |  |
| 15 | 102.0026 | 1 | 1.6968/55.5 |  |
| 16 | 36.4508 | 1.3 | air |  |
| 17 | 160.8567 | 3 | 1.64769/33.8 |  |
| 18 | -160.8567 | d18 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| image_1 | paraxial image behind the last surface | position 1 | 42.203 | mm | 0.17 | printed | Table II, in text.md |
| image_2 | paraxial image behind the last surface | position 2 | 60.213 | mm | 0.3 | printed | Table II, in text.md |
| magnification_2 | magnification | position 2 | -1 |  | 0.004 | printed | Table II, "Equi-Magnification", in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The focal length was calculated: 45.30 mm.
- The object distance of position 2 is not printed. It was calculated from the magnification of 1.
- The focal lengths of the first lens and of the rear group are -53.34 mm and -250.00 mm in the
  trace, as printed.
- The table was read by an AI from the text of the patent and traced before it was taken.
