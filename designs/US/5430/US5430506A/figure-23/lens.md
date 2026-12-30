# Eye examination lens of 79 diopters with an adapter lens to 93 diopters, aspheric

- lens: US5430506A/figure-23
- source: US5430506A
- example: Text for FIG. 23, in text.md
- type: indirect ophthalmoscopy lens
- elements: 2
- surfaces: sphere, conic
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 10.72
- wavelength_um: 0.5876
- reading: AI

## Description

An eye doctor holds this lens in front of the patient's eye. It makes a picture of the retina in the
air, and the doctor looks at that picture with a slit-lamp microscope. It also has to image the
pupil of the eye onto the pupil of the microscope. An adapter lens in front of it changes the power.
From the patent "Indirect ophthalmoscopy lens for use with slit lamp biomicroscope" by Donald A.
Volk.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- The patent gives one index for each material, without its dispersion.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Aperture: not given.
- Field: not given.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 3.129 | 1.491 | plane side of adapter lens 134 |
| 2 | -24.55 | 0.25 | air | surface 148, asphere |
| 3 | 18.82 | 9.41 | 1.734 | surface 146, asphere |
| 4 | -14.39 | 7.245584 | air | surface 144, asphere |

Materials are index / Abbe number.

| surface | K |
|---|---|
| 2 | -12.25 |
| 3 | -6.8644 |
| 4 | -1.625625 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length | object at infinity | 10.72 | mm | 0.0429 | printed | text for FIG. 24, printed as a power of 93.3 diopters |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The text names polymethyl methacrylate for the adapter lens as well as glass. The index 1.491 of
  this plastic fits its nominal power of 20 diopters.
- Object: the light from one point of a healthy, relaxed eye leaves the eye as a parallel beam, so
  the object is at infinity.
- The patent gives the eccentricity e of each surface. The conic constant is minus its square.
- Stop: the pupil of the eye. The patent does not give its distance for this lens.
- The table was read by an AI from the text of the patent and traced before it was taken.
