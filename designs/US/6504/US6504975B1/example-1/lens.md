# Coupling lens from laser diode to glass fiber with a diffractive back face, f = 1.093 mm

- lens: US6504975B1/example-1
- source: US6504975B1
- example: FIRST EXAMPLE, TABLE 1 and TABLE 2
- type: laser diode coupling lens
- elements: 1
- surfaces: sphere, even asphere, diffractive
- materials: model glass
- configurations: 1
- object: finite
- wavelength_um: 0.78
- reading: AI

## Description

A tiny plastic lens that brings the light of a laser diode into a glass fiber. Its back face carries
fine rings (diffractive). They keep the focus in place when the lens gets warm, and they let only a
part of the light through, because the laser is too strong. By Matsushita.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the design wavelength, 780 nm.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The diffractive face is written the way of the patent: as a layer of no thickness between two
  almost equal aspheric faces with the index 7901 (Sweatt model). So a package needs no grating for
  it.

## System

- Object at a distance of 0.1407 from surface 1.
- Stop: not given in the text. Use surface 3. No expected value depends on it.
- Numerical aperture at the object 0.2.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.3 | 1.480000 | window of the laser |
| 2 | infinity | 1 | air |  |
| 3 | 1.183841 | 1 | 1.523306 | coupling lens, resin, asphere |
| 4 | -1.257 | 0 | 7901.000000 | diffractive layer, asphere |
| 5 | -1.25695 | 2.4151 | air | asphere |

Materials are the index at 780 nm.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | -0.972684 | -3.79205E-01 | 3.87138E-01 | 3.16389E+00 | -9.42199E+00 |
| 4 | 0.744535 | -2.4325E-02 | 2.62887E-01 | 1.79167E+00 | -4.4555E+00 |
| 5 | 0.744414 | -2.43133E-02 | 2.6285E-01 | 1.79187E+00 | -4.45597E+00 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.093 | mm | 0.00437 | printed | text (14) |
| track | distance from object to image |  | 4.856 | mm | 0.001 | printed | text (14) |
| bf | distance from the last surface to the fiber |  | 2.4151 | mm | 0.03 | printed | TABLE 1 |

## Printed but not compared

- Focal length of the rings alone, 4 mm.

## Notes

- The text gives numerical apertures of 0.2 to 0.4 on the laser side for such lenses in general,
  without a value for this one. 0.2 is taken, because the light is sharp up to about there: rays at
  0.25 miss the focus by 0.03 mm along the axis.
- The table was read by an AI from the text of the patent and traced before it was taken.
