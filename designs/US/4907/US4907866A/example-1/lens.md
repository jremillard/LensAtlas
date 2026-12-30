# Wide-angle zoom lens with gradient glass, first group negative, example 1

- lens: US4907866A/example-1
- source: US4907866A
- example: Example 1
- type: zoom lens
- elements: 5
- surfaces: sphere
- materials: radial gradient index, model glass
- configurations: 3
- object: infinity
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens for a 35 mm camera that starts at a wide angle. The front group is negative, the next
one positive, and their distance shrinks for long focal lengths. Two lenses are made of gradient
glass, whose index changes with the distance from the axis or along it. This saves lenses. The table
is scaled to a focal length of 100 at the wide end. From Canon.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Index: n(r) = N0 + N1 r² + N2 r⁴ + …, where r is the distance from the axis. It does not change
  along the axis.

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Aperture: see the table.
- Half field: see the table.
- Wavelengths: 0.4358, 0.5876 um. The main one is 0.5876 um.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d10 |
|---|---|---|---|---|---|
| 1 | 100 | 4 | 31 | 95.8284 | 122.514 |
| 2 | 140 | 4 | not given | 45.6001 | 149.578 |
| 3 | 190 | 4 | 17.55 | 12.5552 | 183.413 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 88.072 | 5.28 | 1.65844/50.9 |  |
| 2 | 54.302 | 25.83 | air |  |
| 3 | -640.871 | 4.72 | 1.65844/50.9 |  |
| 4 | 124.363 | 7.46 | air |  |
| 5 | 87.335 | 8.56 | 1.72825/28.5 |  |
| 6 | 181.835 | d6 | air |  |
| 7 | 81.535 | 27.15 | gradient 1 |  |
| 8 | 150.326 | 28.76 | air |  |
| 9 | -2292.783 | 9.29 | gradient 2 |  |
| 10 | -275.983 | d10 | air |  |

Materials are index / Abbe number, or a gradient glass of the table below.

| gradient | wavelength (um) | N0 | N1 | N2 | N3 |
|---|---|---|---|---|---|
| 1 | 0.5876 | 1.60311 | -1.08471E-04 | -1.9218E-08 | -5.9089E-12 |
| 1 | 0.4358 | 1.61539 | -1.07847E-04 | -1.89218E-08 | -5.814E-12 |
| 2 | 0.5876 | 1.5927 | 1.29581E-04 | 1.0509E-07 | 6.49298E-11 |
| 2 | 0.4358 | 1.61455 | 1.37053E-04 | 1.07045E-07 | 6.54842E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 100 | mm | 0.4 | printed | table of the variable spaces |
| f_2 | focal length | position 2 | 140 | mm | 0.56 | printed | table of the variable spaces |
| f_3 | focal length | position 3 | 190 | mm | 0.76 | printed | table of the variable spaces |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Lengths are for a focal length of 100 at the short end, as in the patent.
- The table was read by an AI from the text of the patent and traced before it was taken.
