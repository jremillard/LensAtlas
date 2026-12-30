# Endoscope objective with gradient glass, f = 1, embodiment 19

- lens: US5359456A/embodiment-19
- source: US5359456A
- example: Embodiment 19
- type: endoscope objective
- elements: 3
- surfaces: sphere
- materials: radial gradient index, model glass
- configurations: 1
- object: finite
- focal_length_mm: 1.0
- f_number: 2.493
- wavelength_um: 0.5876
- reading: AI

## Description

An objective for the tip of an endoscope. The image lies on the flat last surface, where an image
guide or a sensor can be cemented on. Lenses of gradient glass behind the stop correct the color of
the edge of the picture. The image has to come out on the last surface, which is a sharp test of the
gradient. From Olympus.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Index: n(r) = N0 + N1 r² + N2 r⁴ + …, where r is the distance from the axis. It does not change
  along the axis.

## System

- Object at a distance of 14.8848 from surface 1.
- Stop: surface 3.
- F-number 2.493 (printed for the lens; the focal length divided by it is used as the entrance pupil
  diameter).
- Field: image heights up to 0.8931.
- Wavelengths: 0.4861, 0.5876, 0.6563 um. The main one is 0.5876 um.
- Image plane: at the last surface, calculated.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.3969 | 1.51633/64.15 |  |
| 2 | 1.1977 | 0.4552 | air |  |
| 3 | infinity | 0.3363 | air | stop |
| 4 | -5.8956 | 2.8473 | gradient 1 |  |
| 5 | -2.8493 | 1.6353 | gradient 2 |  |
| 6 | infinity | 0 | air |  |

Materials are index / Abbe number, or a gradient glass of the table below.

| gradient | wavelength (um) | N0 | N1 | N2 | N3 |
|---|---|---|---|---|---|
| 1 | 0.5876 | 1.8 | -2.0467E-01 | 2.3281E-03 | -5.6073E-04 |
| 1 | 0.4861 | 1.8112 | -2.0769E-01 | 2.3749E-03 | -5.7381E-04 |
| 1 | 0.6563 | 1.7952 | -2.0338E-01 | 2.308E-03 | -5.5512E-04 |
| 2 | 0.5876 | 1.6 | 4.3667E-02 | -8.6348E-03 | 2.0563E-04 |
| 2 | 0.4861 | 1.6105 | 5.335E-02 | -1.0425E-02 | 3.047E-04 |
| 2 | 0.6563 | 1.5955 | 3.9517E-02 | -7.8676E-03 | 1.6317E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.004 | printed | heading of embodiment 19 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent does not print the image distance. The paraxial image falls on the flat last surface
  (within 0.01 mm), so that surface is taken as the image plane.
- The table was read by an AI from the text of the patent and traced before it was taken.
