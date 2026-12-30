# Infrared endoscope with an infrared camera lens, 4.5 µm, 80 degrees

- lens: US5833596A/table-2
- source: US5833596A
- example: Table II, in text.md
- type: endoscope objective
- elements: 22
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- half_field_deg: 40
- wavelength_um: 5.0
- reading: AI

## Description

A second rigid endoscope that sees heat, with a wider view and fewer surfaces. A sapphire window, a
three-lens objective, two relays of thick germanium rods with curved ends, and a coupling lens. The
stop is a warm aperture just in front of the cold camera chip.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at 5 µm, from published data for the named materials: germanium 4.0159,
  sapphire 1.6239, AMTIR-1 2.5102, silicon 3.4223. The patent prints none.

## System

- Object at a distance of 38 from surface 1.
- Stop: surface 42.
- Aperture: 4.657658 mm diameter at the stop.
- Field: object heights up to 34.757.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 1 | 1.6239 | sapphire |
| 2 | infinity | 0.2823707 | air |  |
| 3 | -33.63722 | 7.82269 | 4.0159 | germanium |
| 4 | -28.4607 | 3.321847 | air |  |
| 5 | infinity | 2.934969 | 2.5102 | AMTIR-1 |
| 6 | 21.22424 | 0.8502458 | air |  |
| 7 | -23.87346 | 2.440304 | 4.0159 | germanium |
| 8 | -10.51052 | 3.243984 | air |  |
| 9 | 44.92244 | 35.42545 | 4.0159 | germanium |
| 10 | -44.92244 | 2.933372 | air |  |
| 11 | -67.0306 | 39.93511 | 4.0159 | germanium |
| 12 | -50.79746 | 2.44055 | air |  |
| 13 | 23.87346 | 10.38484 | 4.0159 | germanium |
| 14 | 16.17904 | 1.191465 | air |  |
| 15 | -16.17904 | 10.38484 | 4.0159 | germanium |
| 16 | -23.87346 | 2.44055 | air |  |
| 17 | 50.79746 | 39.93511 | 4.0159 | germanium |
| 18 | 67.0306 | 2.933372 | air |  |
| 19 | 44.92244 | 35.42545 | 4.0159 | germanium |
| 20 | -44.92244 | 2.933372 | air |  |
| 21 | -67.0306 | 39.93511 | 4.0159 | germanium |
| 22 | -50.79746 | 2.44055 | air |  |
| 23 | 23.87346 | 10.38484 | 4.0159 | germanium |
| 24 | 16.17904 | 1.191465 | air |  |
| 25 | -16.17904 | 10.38484 | 4.0159 | germanium |
| 26 | -23.87346 | 2.44055 | air |  |
| 27 | 50.79746 | 39.93511 | 4.0159 | germanium |
| 28 | 67.0306 | 2.933372 | air |  |
| 29 | 44.92244 | 4.360447 | 4.0159 | germanium |
| 30 | 139.0929 | 3.733955 | air |  |
| 31 | infinity | 2.908821 | air |  |
| 32 | -139.0929 | 4.360447 | 4.0159 | germanium |
| 33 | -44.92244 | 0.6654 | air |  |
| 34 | 11.20902 | 4.126468 | 4.0159 | germanium |
| 35 | 7.2009 | 1.462381 | air |  |
| 36 | infinity | 26.75623 | 2.5102 | AMTIR-1 |
| 37 | 38.99154 | 0.4084151 | air |  |
| 38 | 76.21524 | 3 | 4.0159 | germanium |
| 39 | -36.02228 | 5.451467 | air |  |
| 40 | infinity | 1 | 1.6239 | sapphire |
| 41 | infinity | 4 | air |  |
| 42 | infinity | 1.016 | 3.4223 | stop, silicon |
| 43 | infinity | 1.7272 | air |  |
| 44 | infinity | 0.508 | 1.6239 | sapphire |
| 45 | infinity | 26.162 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf | image distance |  | 26.162 | mm | 0.35 | printed | Table II, surface 45 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The text prints a working F-number of 5.5 and a working distance of 38 mm.
- The text says that the data are optimized for 5 µm; it also names 4.5 µm as a working wavelength.
- The table was read by an AI from the text of the patent and traced before it was taken.
