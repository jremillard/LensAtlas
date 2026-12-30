# Illumination lens of a lithography machine with a diffractive plate, 191.661 mm

- lens: US5991088A/example-4
- source: US5991088A
- example: Numerical Example 4 in text.md
- type: lithography, illumination
- elements: 6
- surfaces: sphere, diffractive
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 191.661
- wavelength_um: 0.2482
- reading: AI

## Description

A lens of Canon that lights the mask of a lithography machine at 248 nm evenly. A flat plate with a
diffractive face can be moved to change the evenness without moving anything else.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- The material column gives the index of fused silica at 248.2 nm.
- Diffractive surface: it adds the optical path φ(r) = C4 r⁴ + C6 r⁶ + C8 r⁸ in mm at the design
  wavelength 248.2 nm, first order, so in radians 2π φ / 0.0002482.

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter 90.
- Field: image heights up to 28.5.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 69.1 | air | stop |
| 2 | 82.114 | 8.5 | 1.508456 | element 1 |
| 3 | 70 | 20 | air |  |
| 4 | 106.227 | 22 | 1.508456 | element 2 |
| 5 | 583.427 | 1 | air |  |
| 6 | 123.864 | 9 | 1.508456 | element 3 |
| 7 | 114.431 | 140.2 | air |  |
| 8 | 133.538 | 39.5 | 1.508456 | element 4 |
| 9 | -214.674 | 1.9 | air |  |
| 10 | 364.832 | 8.5 | 1.508456 | element 5 |
| 11 | 193.139 | 27.4 | air |  |
| 12 | infinity | 8 | 1.508456 | element 6 |
| 13 | infinity | 28.9 | air | to the image, diffractive |

Materials are the refractive index. The patent prints no Abbe numbers.

| surface | C4 | C6 | C8 |
|---|---|---|---|
| 13 | 1.34182E-07 | -2.00329E-11 | 5.91522E-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 191.661 | mm | 0.767 | printed | Numerical Example 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The light source image stands at the stop in front of the lens, and the lens spreads its light
  evenly over a circle of 57 mm diameter. Real lithography machines have the masking blades there.
- The last thickness is the printed distance to the lit surface. The paraxial focus lies 24.81 mm
  behind the last lens.
- The patent moves the plates with the aspheric or diffractive face (positions A and B) to make the
  edge of the lit circle brighter or darker. The text gives only one set of distances; the other is
  missing in it. The set belongs to position B, because it gives the focal length 191.661 of
  position B; position A has 191.215.
- The patent writes the diffractive face as a thin layer with the index 10001. Here it is an ideal
  phase: each coefficient is 10000 times the printed one, with the sign turned, because the layer
  starts at the curved face and ends at a plane. The aspheric plate of example 1 does the same with
  glass and has nearly the same path differences.
- The table was read by an AI from the text of the patent and traced before it was taken.
