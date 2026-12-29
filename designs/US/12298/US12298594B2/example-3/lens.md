# Microscope objective, 16 elements, 3 mm

- lens: US12298594B2/example-3
- source: US12298594B2
- example: Example 3
- type: microscope objective
- elements: 16
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3
- wavelength_um: 0.248
- reading: program

## Description

A microscope objective by KYOCERA SOC Corporation from the patent "Objective lens". It has 16
elements with spherical surfaces only. The focal length is 3 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the wavelength 248 nm. The patent gives no Abbe numbers.
- The surfaces are in the order of the patent. The light comes from the side of the image and is
  focused on the specimen.

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter 5.1.
- Field: image heights up to 0.12.
- Specimen at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 11.0094 | air |  |
| 2 | infinity | -11.0094 | air |  |
| 3 | -22.3402 | 1.8 | 1.50859 | element 1 |
| 4 | 7.17567 | 8.10609 | air |  |
| 5 | -44.43423 | 3.3 | 1.46801 | element 2 |
| 6 | -8.70272 | 0.18 | air |  |
| 7 | 36.35888 | 2.1 | 1.50859 | element 3 |
| 8 | 10.43492 | 14.55939 | air |  |
| 9 | 282.21761 | 4.8 | 1.46801 | element 4 |
| 10 | -70.75262 | 11.35333 | air |  |
| 11 | -14.2695 | 2.4 | 1.50859 | element 5 |
| 12 | -323.27566 | 0.18 | air |  |
| 13 | 132.70794 | 7.8 | 1.46801 | element 6 |
| 14 | -22.8897 | 0.18 | air |  |
| 15 | -138.82139 | 3 | 1.50859 | element 7 |
| 16 | 37.64485 | 0.70327 | air |  |
| 17 | 40.45785 | 10.8 | 1.46801 | element 8 |
| 18 | -31.07047 | 0.18 | air |  |
| 19 | -321.91029 | 3 | 1.50859 | element 9 |
| 20 | 35.04481 | 1.03422 | air |  |
| 21 | 40.75363 | 8.1 | 1.46801 | element 10 |
| 22 | -76.13994 | 0.18 | air |  |
| 23 | 42.70689 | 6.6 | 1.46801 | element 11 |
| 24 | -143.05865 | 3.06598 | air |  |
| 25 | -40.96987 | 2.4 | 1.50859 | element 12 |
| 26 | -257.26589 | 0.18 | air |  |
| 27 | 32.6875 | 3 | 1.50859 | element 13 |
| 28 | 19.97397 | 1.6088 | air |  |
| 29 | 23.15263 | 7.2 | 1.46801 | element 14 |
| 30 | -317.70608 | 0.18 | air |  |
| 31 | 16.329 | 6 | 1.46801 | element 15 |
| 32 | 43.20947 | 0.18 | air |  |
| 33 | 10.53277 | 6.3 | 1.46801 | element 16 |
| 34 | 31.08631 | 6.26999 | air | to the specimen |

Materials are given by their index.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3 | mm | 0.012 | printed | table or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 6.26999 | mm | 0.0251 | printed | printed distance to the object plane |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program. The lens was only taken if the printed focal length follows from
  it, within 0.6 %.
- Aperture: it is 2 × focal length × numerical aperture, with the printed numerical aperture of
  0.85.
- Field: the patent prints a field of view with the diameter 0.24.
