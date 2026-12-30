# Miniature camera lens, 3 elements, 4.298 mm, f/4.15

- lens: US7196855B2/example-5
- source: US7196855B2
- example: Example 5, in text.md
- type: miniature camera lens
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.298
- f_number: 4.15
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Konica Corporation from the patent "Image-capturing lens, image-capturing
device and image capturing unit". It has 3 elements and 6 aspheric surfaces. The focal length is
4.298 mm at f/4.15.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Field: image heights up to 2.5.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 6.859 | 1.2 | 1.58313 / 59.4 | element 1, asphere |
| 2 | -2.876 | 1 | air | asphere |
| 3 | -1.211 | 0.8 | 1.607 / 27 | element 2, asphere |
| 4 | -3.191 | 0.1 | air | asphere |
| 5 | 1.309 | 1.12 | 1.525 / 56 | element 3, asphere |
| 6 | 1.947 | 0.64 | air | asphere |
| 7 | infinity | 0.3 | 1.51633 / 64.1 |  |
| 8 | infinity | 0.2 | air |  |
| 9 | infinity | 0.45 | 1.51633 / 64.1 |  |
| 10 | infinity | 0.494039 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | -0.624549 | -3.20099E-02 | -8.77267E-02 | 4.38838E-01 | -7.72154E-01 | 0 |
| 2 | -4.29483 | -3.9659E-02 | -3.49514E-02 | 3.22673E-02 | -1.38774E-02 | 0 |
| 3 | -7.39263 | -5.4543E-02 | 6.71626E-02 | -5.89742E-02 | 3.16951E-02 | -6.38272E-03 |
| 4 | -1.564923 | 2.91194E-02 | 9.9504E-03 | -3.16406E-03 | 6.04822E-04 | -1.51858E-05 |
| 5 | -5.25824 | -2.17915E-03 | -1.1808E-03 | 1.55145E-04 | 5.72196E-05 | -1.12386E-05 |
| 6 | -5.2139 | -2.39973E-02 | 5.44891E-03 | -1.51952E-03 | 2.57636E-04 | -1.81089E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.298 | mm | 0.0172 | printed | lens table of Example 5 in text.md |
| bf | paraxial focus from the last surface of the table |  | 0.503 | mm | 0.006 | printed | lens table of Example 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `bf` (calculated 0.494039). The
  patent means something else, or the number was misread.
- Field: the patent prints 2Y = 5, the diagonal of the image.
