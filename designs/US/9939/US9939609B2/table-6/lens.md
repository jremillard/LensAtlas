# Lens with several focus positions, 17 elements, 3.44 to 3.434 mm

- lens: US9939609B2/table-6
- source: US9939609B2
- example: Table 6, TABLE-US-00006 in text.md
- type: lens with several focus positions
- elements: 17
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 3.44 to 3.434
- wavelength_um: 0.5876
- reading: program

## Description

A lens with several focus positions by PANASONIC INTELLECTUAL PROPERTY MANAGEMENT CO., LTD. from the
patent "Lens system, interchangeable lens device, and camera system". It has 17 elements with
spherical surfaces only. The focal length is 3.44 to 3.434 mm. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at a distance of 20 from surface 1.
- Stop: surface 1.
- Numerical aperture at the object 0.42.
- Field: image heights up to 10.81.
- Image plane: the last thickness is the calculated paraxial image of the object.

| position | focal length | d9 | d27 |
|---|---|---|---|
| 1 | 3.4403 | 22 | 55.690941 |
| 2 | 3.4372 | 12 | 55.756792 |
| 3 | 3.4341 | 2 | 55.822568 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -27.737 | 2.6448 | 2.00272 / 19.3 | element 1, stop |
| 2 | -18.1003 | 0.7 | air |  |
| 3 | -98.6648 | 0.7 | 2.001 / 29.1 | element 2 |
| 4 | 141.2835 | 4.4755 | 1.497 / 81.6 | element 3 |
| 5 | -21.9253 | 0.7 | air |  |
| 6 | 68.8193 | 4.5305 | 1.437 / 95.1 | element 4 |
| 7 | -28.0073 | 0.9 | 1.7552 / 27.5 | element 5 |
| 8 | 2351.5218 | 3.5787 | 1.437 / 95.1 | element 6 |
| 9 | -32.0004 | d9 | air |  |
| 10 | 61.3692 | 1.9636 | 1.58913 / 61.3 | element 7 |
| 11 | 28.9411 | 5.2044 | 1.437 / 95.1 | element 8 |
| 12 | -40.734 | 13.0064 | air |  |
| 13 | -33.6315 | 0.7 | 1.8042 / 46.5 | element 9 |
| 14 | -63.6315 | 3.5 | air |  |
| 15 | -31.4631 | 0.9 | 1.5927 / 35.4 | element 10 |
| 16 | 36.1078 | 2.4851 | 2.00069 / 25.5 | element 11 |
| 17 | 128.6248 | 2 | air |  |
| 18 | 63.0214 | 1.9535 | 1.437 / 95.1 | element 12 |
| 19 | 144.9524 | 2.3 | air |  |
| 20 | 44.2027 | 3.3982 | 1.497 / 81.6 | element 13 |
| 21 | -42.1005 | 0.9 | 2.001 / 29.1 | element 14 |
| 22 | -72.0996 | 52.9825 | air |  |
| 23 | 37.9894 | 3.3085 | 1.68893 / 31.2 | element 15 |
| 24 | -12.7828 | 0.768 | 1.713 / 53.9 | element 16 |
| 25 | 54.9823 | 21.5405 | air |  |
| 26 | -10.509 | 0.7 | 1.8042 / 46.5 | element 17 |
| 27 | -202.9558 | d27 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 3.4403 | mm | 0.0138 | printed | TABLE-US-00006 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 55.71865 | mm | 0.223 | printed | TABLE-US-00006 or the text next to it |
| f_2 | focal length | position 2 | 3.4372 | mm | 0.0137 | printed | TABLE-US-00006 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 55.78452 | mm | 0.223 | printed | TABLE-US-00006 or the text next to it |
| f_3 | focal length | position 3 | 3.4341 | mm | 0.0137 | printed | TABLE-US-00006 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 55.85032 | mm | 0.223 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: distance to the image,
  object distance.
- **Doubtful values** `bf_1` (calculated -13.0775), `bf_2` (calculated -12.9107), `bf_3` (calculated
  -12.7442): printed BF is the image distance for an object 20 mm before surface 1, not for
  infinity.
- Field: the plots of the patent are labelled up to this height.
- Aperture: the plots of the patent are labelled with this numerical aperture. It is on the side of
  the object: the lens magnifies about 10 to 20 times.
