# Phone camera lens with a diffractive surface, 4 elements, 4.21 mm, f/2.8

- lens: US8451546B2/example-5
- source: US8451546B2
- example: example 5
- type: miniature camera lens
- elements: 4
- surfaces: even asphere, diffractive
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.21
- f_number: 2.8
- wavelength_um: 0.58756
- reading: AI

## Description

A camera lens for a phone with four plastic elements and a cover glass. By Panasonic, from the
patent "Image pickup lens, image pickup device using same, and portable device equipped with the
image pickup device". A diffractive pattern on the back of the first element corrects the color
error.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z.
- Index and Abbe number are at the d line (587.6 nm).
- Conic and asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and
  r is the distance from the axis. K = 0 is a sphere.
- Diffractive surface: it adds the optical path φ(r) = C2 r² + C4 r⁴ in mm at the design wavelength
  of 0.54607 um, first order, so in radians 2π φ / 0.00054607. At another wavelength λ the path is φ
  λ / 0.54607. A negative C2 focuses.

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter 1.504.
- Fields, field angle in deg as (x, y): (0, 0), (0, 18.6), (0, 25.2), (0, 33.5).
- Wavelengths: 0.58756, 0.43583, 0.48613, 0.54607, 0.65627 um. The main one is 0.58756 um.
- Image: surface 12, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 0.000 | air | stop |
| 2 | even asphere | 2.279 | 0.973 | 1.53113 / 55.8 | surface 1 in the patent |
| 3 | even asphere | -6.465 | 0.100 | air | surface 2 in the patent, diffractive |
| 4 | even asphere | 5.325 | 0.461 | 1.607 / 27.59 | surface 3 in the patent |
| 5 | even asphere | 1.907 | 0.408 | air | surface 4 in the patent |
| 6 | even asphere | -22.039 | 1.779 | 1.53113 / 55.8 | surface 5 in the patent |
| 7 | even asphere | -1.422 | 0.482 | air | surface 6 in the patent |
| 8 | even asphere | -7.212 | 0.300 | 1.53113 / 55.8 | surface 7 in the patent |
| 9 | even asphere | 1.640 | 0.546 | air | surface 8 in the patent |
| 10 | sphere | infinity | 0.500 | 1.5168 / 64.2 | surface 9 in the patent |
| 11 | sphere | infinity | 0.0500 | air | surface 10 in the patent |
| 12 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | -8.179526E-01 | 4.001257E-03 | -2.202514E-03 | -2.918561E-03 | -9.439403E-03 | 4.026553E-02 | -3.365231E-02 |
| 3 | -6.153793E+01 | 7.738761E-03 | -5.421622E-02 | 5.240281E-02 | 2.012572E-02 | -4.303284E-02 | 1.066032E-02 |
| 4 | 0 | 9.687517E-04 | -6.523900E-02 | 5.161630E-02 | 5.015763E-02 | -6.857467E-02 | 1.908394E-02 |
| 5 | -2.566250E+00 | 1.820178E-02 | -2.043777E-02 | 8.337973E-03 | 2.620326E-02 | -1.870576E-02 | 2.771670E-03 |
| 6 | 3.370643E+02 | 4.482704E-03 | 3.025361E-03 | -3.090085E-03 | -1.016572E-03 | 2.153760E-03 | 0 |
| 7 | -4.058037E+00 | -2.491116E-02 | 1.161538E-02 | -3.519788E-03 | 1.927997E-03 | -2.743423E-04 | -8.262038E-06 |
| 8 | 0 | -5.817165E-02 | 1.482618E-02 | -3.905026E-04 | -1.572583E-04 | 1.118450E-05 | 0 |
| 9 | -7.989062E+00 | -4.862609E-02 | 1.104810E-02 | -2.247406E-03 | 2.307285E-04 | -9.524848E-06 | 0 |

| surface | C2 | C4 |
|---|---|---|
| 3 | -4.513618E-03 | 2.905797E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.21 | mm | 0.017 | printed | table 20 |
| bf | paraxial focus from surface 11 |  | 0.0500 | mm | 0.017 | printed | table 17, last distance |

## Printed but not compared

- Plots of the aberrations: see the PDF.
- Total length, the sum of all distances with the full thickness of the plate: 5.6 mm. Largest image
  height: 2.835 mm.

## Notes

- The numbers were typed in by an AI from the patent's text and tested with an independent ray
  tracer. The spots are 0.0001 mm RMS on the axis and at most 0.0027 mm up to the field of the
  printed image height.
- The sign of the diffractive terms was tested. With the printed sign the focus moves by less than
  0.009 mm between blue, green and red. With the other one nothing is sharp.
- Three cells of A14 are empty in table 18B, for the surfaces 5, 7 and 8 of the patent. They are
  taken as 0.
