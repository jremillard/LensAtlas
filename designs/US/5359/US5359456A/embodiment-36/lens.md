# Endoscope objective with gradient glass, f = 1, embodiment 36

- lens: US5359456A/embodiment-36
- source: US5359456A
- example: Embodiment 36
- type: endoscope objective
- elements: 3
- surfaces: sphere
- materials: radial gradient index
- configurations: 1
- object: finite
- focal_length_mm: 1.0
- f_number: 2.503
- wavelength_um: 0.5876
- reading: AI

## Description

An objective for the tip of an endoscope. The image lies on the flat last surface, where an image
guide or a sensor can be cemented on. A lens of gradient glass behind the stop has strong power of
its own, so few lenses are needed and the field is flat. The image has to come out on the last
surface, which is a sharp test of the gradient. From Olympus.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Index: n(r) = N0 + N1 r² + N2 r⁴ + …, where r is the distance from the axis. It does not change
  along the axis.

## System

- Object at a distance of 14.7085 from surface 1.
- Stop: surface 3.
- F-number 2.503 (printed for the lens; the focal length divided by it is used as the entrance pupil
  diameter).
- Field: image heights up to 0.8825.
- Wavelengths: 0.4861, 0.5876, 0.6563 um. The main one is 0.5876 um.
- Image plane: at the last surface, calculated.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.3922 | gradient 1 |  |
| 2 | 1.3187 | 0.4372 | air |  |
| 3 | infinity | 0.3327 | air | stop |
| 4 | -6.2473 | 2.8124 | gradient 2 |  |
| 5 | -2.9122 | 1.6332 | gradient 3 |  |
| 6 | infinity | 0 | air |  |

Materials are index / Abbe number, or a gradient glass of the table below.

| gradient | wavelength (um) | N0 | N1 | N2 | N3 |
|---|---|---|---|---|---|
| 1 | 0.5876 | 1.6 | -2.4865E-02 | 7.081E-03 | -7.5187E-03 |
| 1 | 0.4861 | 1.6084 | -2.7269E-02 | 7.2462E-03 | -8.045E-03 |
| 1 | 0.6563 | 1.5964 | -2.3835E-02 | 7.0102E-03 | -7.2932E-03 |
| 2 | 0.5876 | 1.8 | -2.0871E-01 | 2.8165E-03 | -7.9986E-04 |
| 2 | 0.4861 | 1.8112 | -2.1171E-01 | 2.8732E-03 | -8.1852E-04 |
| 2 | 0.6563 | 1.7952 | -2.0743E-01 | 2.7922E-03 | -7.9187E-04 |
| 3 | 0.5876 | 1.6 | 4.4519E-02 | -9.2446E-03 | 2.9229E-04 |
| 3 | 0.4861 | 1.6105 | 5.4681E-02 | -1.1161E-02 | 4.3311E-04 |
| 3 | 0.6563 | 1.5955 | 4.0164E-02 | -8.4232E-03 | 2.3193E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.004 | printed | heading of embodiment 36 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent does not print the image distance. The paraxial image falls on the flat last surface
  (within 0.01 mm), so that surface is taken as the image plane.
- The table was read by an AI from the text of the patent and traced before it was taken.
