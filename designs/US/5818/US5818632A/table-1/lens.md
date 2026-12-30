# Fizeau interferometer lens F/1.5 with a diffractive surface, 100 mm wide

- lens: US5818632A/table-1
- source: US5818632A
- example: TABLE I (FIG. 1)
- type: interferometer lens
- elements: 4
- surfaces: sphere, diffractive
- materials: model glass
- configurations: 1
- object: infinity
- f_number: 1.5
- wavelength_um: 0.6328
- reading: AI

## Description

A lens for testing curved mirrors and lenses in a Fizeau interferometer. Laser light enters parallel
and leaves as a perfect sphere. The last face is hollow and its center is the focus, so the light
meets this face head-on everywhere. A part of it is reflected there and serves as the reference. One
flat face carries fine rings (diffractive) that take the place of further lenses. By Melles Griot.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at 632.8 nm.
- Diffractive surface: it adds the optical path φ(r) = C2 r² + C4 r⁴ + C6 r⁶ + C8 r⁸ in mm at the
  design wavelength of 632.8 nm, first order, so in radians 2π φ / 0.0006328. A negative C2 focuses.
  The patent numbers the terms C1 to C4. Here the number is the power of r.

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- F-number 1.5 (design of FIG. 1).
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 167.97 | 16.9 | 1.58667 |  |
| 2 | infinity | 3.91 | air |  |
| 3 | infinity | 15.24 | 1.45702 | diffractive, window of fused silica |
| 4 | infinity | 2.54 | air |  |
| 5 | 81.16 | 21.2 | 1.51509 |  |
| 6 | infinity | 12.7 | 1.45702 |  |
| 7 | 104.76 | 104.82 | air |  |

Materials are the index at 632.8 nm.

| surface | C2 | C4 | C6 | C8 |
|---|---|---|---|---|
| 3 | -1.6036E-04 | 1.9122E-08 | -5.0864E-15 | 7.7406E-18 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| focus | distance from the last surface to the focus | object at infinity | 104.76 | mm | 0.2 | printed | text (7): the rays are perpendicular to S8, so the focus is at its center, radius of S8 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table prints the indices 1.589, 1.458 and 1.517 for the d line with the Abbe numbers 61.3,
  67.8 and 64.2. These are the glasses SK5, fused silica and BK7. Their catalog indices at the laser
  wavelength are used here: 1.58667, 1.45702 and 1.51509.
- With these numbers all rays up to 49 mm from the axis meet 104.82 mm behind the last surface,
  within 0.0002 mm. That is the center of the last surface.
- The table prints 96.30 mm as the last distance D7. This is the distance from the rim: the hollow
  of the last face is 8.5 mm deep at 41.4 mm from the axis.
- Left out: TABLE II, an F/3.3 lens. It prints the same radii 81.16 and 104.76 as TABLE I for the
  surfaces S5 and S8, but with them the light does not become a clean sphere and the last distance
  of 289.25 mm does not fit. The two radii were probably copied from TABLE I by mistake. About 179.7
  and 289.25 mm would work, but they are not printed.
- The table was read by an AI from the text of the patent and traced before it was taken.
